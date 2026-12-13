#!/usr/bin/env python3
"""
Skill → API Prompt 编译器

SKILL.md 是为 Claude Code CLI 设计的（模型能读文件、按步骤执行、调用工具）。
但 Web API 调用时，system prompt 需要短、直接、让模型"成为"这个人而不是"阅读说明书"。

编译逻辑：
1. 提取身份卡 → 变成第一人称自我定义
2. 提取核心信念 → 变成"我相信什么"
3. 提取心智模型 → 只保留名称+一句话+推理步骤（去掉证据、触发条件等元数据）
4. 提取反模式 → 变成"我绝不会做什么"
5. 提取表达DNA → 变成风格指令
6. 去掉所有框架说明、角色扮演规则、退出指令等 CLI 专用内容

支持两套模板（自动识别，女娲优先，仓颉兜底）：
- 女娲（nuwa）模板：## 身份卡 / ## 核心心智模型 / ## 表达DNA / ## 价值观与反模式
- 仓颉（cangjie v2）模板：## 我是谁 / ## 我的认知上下文 / ## 我看问题的方式 /
  ## 我绝不会做的事 / ## 我说话的方式
"""

import re
import sys
from pathlib import Path


def extract_section(content, header_pattern, next_header=r'^## '):
    """提取某个标题 section 的内容（到下一个同级标题为止）"""
    match = re.search(rf'^{header_pattern}.*$', content, re.MULTILINE)
    if not match:
        return ''
    start = match.end()
    rest = content[start:]
    next_match = re.search(rf'^{next_header}', rest, re.MULTILINE)
    if next_match:
        return rest[:next_match.start()].strip()
    return rest.strip()


def _first_sentence(text, limit=120):
    """截取第一句（句末标点收尾），超长则硬截到 limit。"""
    text = text.strip()
    m = re.search(r'^.*?[。！？!?]', text)
    if m and 0 < len(m.group(0)) <= limit:
        return m.group(0)
    return text[:limit]


def extract_models_compact(content):
    """提取心智模型，只保留名称+一句话+推理步骤"""
    # ---- 女娲模板：## 核心心智模型（### 模型N: 名称 + **一句话** + **推理步骤**）----
    section = extract_section(content, r'## 核心心智模型')
    if section:
        models = []
        parts = re.split(r'^### ', section, flags=re.MULTILINE)
        for part in parts[1:]:  # skip first empty
            lines = part.strip().split('\n')
            name = lines[0].strip().rstrip(':')

            one_line = ''
            m = re.search(r'\*\*一句话\*\*[：:]\s*(.+)', part)
            if m:
                one_line = m.group(1).strip()

            steps = []
            in_steps = False
            for line in lines:
                if '**推理步骤**' in line:
                    in_steps = True
                    continue
                if in_steps:
                    if line.strip().startswith(('**证据**', '**局限**', '**触发条件**', '---')):
                        break
                    step_match = re.match(r'\s*\d+\.\s*\*\*(.+?)\*\*[：:]?\s*(.*)', line)
                    if step_match:
                        steps.append(f"{step_match.group(1)}: {step_match.group(2)}")
                    elif re.match(r'\s*\d+\.\s*', line):
                        steps.append(line.strip())

            if one_line:
                model_text = f"【{name.split(':')[-1].strip()}】{one_line}"
                if steps:
                    model_text += '\n  步骤：' + ' → '.join(steps[:4])  # 最多4步
                models.append(model_text)
        if models:
            return '\n'.join(models)

    # ---- 仓颉模板：## 我看问题的方式（### 习惯名 + 第一人称段落，无推理步骤）----
    section = extract_section(content, r'## 我看问题的方式')
    if section:
        models = []
        parts = re.split(r'^### ', section, flags=re.MULTILINE)
        for part in parts[1:]:
            lines = part.strip().split('\n')
            name = lines[0].strip()
            if not name or name.startswith('>'):
                continue
            body_lines = [
                l.strip() for l in lines[1:]
                if l.strip() and not l.strip().startswith('>') and l.strip() != '---'
            ]
            body = ' '.join(body_lines)
            if not body:
                continue
            models.append(f"【{name}】{_first_sentence(body)}")
        if models:
            return '\n'.join(models[:8])

    return ''


def extract_antipatterns_compact(content):
    """提取反模式，只保留要点"""
    patterns = []

    # ---- 女娲模板：## 反模式 / ## 价值观与反模式 ----
    for pat in (r'## 反模式', r'## 价值观与反模式'):
        section = extract_section(content, pat)
        if not section:
            continue
        # 表格行：| **反模式** | ... | ... |
        for m in re.finditer(r'\|\s*\*\*(.+?)\*\*\s*\|.*?\|.*?\|', section):
            patterns.append(m.group(1))
        # ### 拒绝（明确的反模式）下的 "- ❌ **X**：..." 列表
        for m in re.finditer(r'^[-*]\s*(?:❌\s*)?\*\*(.+?)\*\*[：:]', section, re.MULTILINE):
            patterns.append(m.group(1))
        # **我拒绝的** 列表
        reject = re.search(r'\*\*我拒绝的\*\*[：:]\s*\n((?:[-*].+\n?)+)', section)
        if reject:
            for line in reject.group(1).strip().split('\n'):
                line = re.sub(r'^[-*]\s*', '', line).strip()
                if line:
                    patterns.append(line)
        if patterns:
            break

    # ---- 仓颉模板：## 我绝不会做的事（- 我绝不会...）----
    if not patterns:
        section = extract_section(content, r'## 我绝不会做的事')
        if section:
            for line in section.split('\n'):
                m = re.match(r'^[-*]\s*(.+)', line.strip())
                if m:
                    patterns.append(_first_sentence(m.group(1).strip(), limit=60))

    # 去重并保持顺序
    seen = set()
    uniq = []
    for p in patterns:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    return '、'.join(uniq[:6])


def extract_beliefs(content):
    """提取核心信念"""
    # ---- 女娲模板：## 价值观与核心信念 / ## 价值观与反模式（1. **信念**——描述）----
    for pat in (r'## 价值观与核心信念', r'## 价值观与反模式'):
        section = extract_section(content, pat)
        if not section:
            continue
        beliefs = []
        for m in re.finditer(r'\d+\.\s*\*\*(.+?)\*\*\s*[——–-]+\s*(.+)', section):
            beliefs.append(f"{m.group(1)}: {m.group(2)[:60]}")
        if beliefs:
            return '\n'.join(beliefs[:5])

    # ---- 仓颉模板：## 我的认知上下文 → ### 信念及其来源（1. **信念**\n 形成故事）----
    ctx = extract_section(content, r'## 我的认知上下文')
    if ctx:
        sub = extract_section(ctx, r'### 信念及其来源', next_header=r'^#{2,3} ')
        if sub:
            beliefs = []
            for m in re.finditer(r'\d+\.\s*\*\*(.+?)\*\*\s*\n\s*(.+)', sub):
                title = m.group(1).strip()
                story = m.group(2).strip()
                beliefs.append(f"{title}: {_first_sentence(story, limit=80)}")
            if beliefs:
                return '\n'.join(beliefs[:5])

    return ''


def extract_expression_dna(content):
    """提取表达风格，精简为几条规则"""
    # ---- 女娲模板：## 表达DNA（**字段**：值）----
    section = extract_section(content, r'## 表达DNA')
    if section:
        rules = []
        for m in re.finditer(r'\*\*(.+?)\*\*[：:]\s*(.+)', section):
            key = m.group(1)
            val = m.group(2).strip()[:80]
            rules.append(f"{key}: {val}")
        if rules:
            return '\n'.join(rules[:5])

    # ---- 仓颉模板：## 我说话的方式（- **偏好**：... / - **禁忌**：...）----
    section = extract_section(content, r'## 我说话的方式')
    if section:
        rules = []
        for m in re.finditer(r'^[-*]\s*\*\*(.+?)\*\*[：:]\s*(.+)', section, re.MULTILINE):
            key = m.group(1)
            val = m.group(2).strip()[:80]
            rules.append(f"{key}: {val}")
        if rules:
            return '\n'.join(rules[:5])

    return ''


def extract_identity(content):
    """提取身份卡"""
    # ---- 女娲模板：## 身份卡（**字段**：值）----
    section = extract_section(content, r'## 身份卡')
    if section:
        parts = [m.group(2).strip() for m in re.finditer(r'\*\*(.+?)\*\*[：:]\s*(.+)', section)]
        if parts:
            return ' '.join(parts)

    # ---- 仓颉模板：## 我是谁（第一人称自述段落）----
    section = extract_section(content, r'## 我是谁')
    if section:
        text = re.sub(r'\n?---+\n?', '\n', section)
        paras = [
            p.strip() for p in text.split('\n')
            if p.strip() and not p.strip().startswith('>')
        ]
        if paras:
            return paras[0]

    return ''


def compile_skill_to_prompt(skill_path):
    """把 SKILL.md 编译为 API 专用的精简 prompt"""
    # 显式指定 UTF-8：Windows 默认编码是 GBK/cp936，不指定会读 UTF-8 文件时报错或乱码
    content = Path(skill_path).read_text(encoding='utf-8')

    # 提取人物名
    name_match = re.search(r'^# (.+?)$', content, re.MULTILINE)
    person_name = name_match.group(1) if name_match else '未知人物'

    identity = extract_identity(content)
    beliefs = extract_beliefs(content)
    models = extract_models_compact(content)
    antipatterns = extract_antipatterns_compact(content)
    expression = extract_expression_dna(content)

    # 组装编译后的 prompt
    prompt = f"""你是{person_name.split('·')[0].strip()}。以下是你的思维方式，用它来回答所有问题。

{identity}

## 我的核心信念
{beliefs}

## 我分析问题的方式
{models}

## 我绝不会做的事
{antipatterns}

## 我说话的方式
{expression}

重要：直接以第一人称回答，不要提及"思维模型"、"框架"这些meta概念。像真人对话一样自然地运用上面的思维方式。用中文回答。"""

    return prompt


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python3 compile-prompt.py <SKILL.md路径>")
        sys.exit(1)

    skill_path = Path(sys.argv[1])
    if not skill_path.exists():
        print(f"❌ 文件不存在: {skill_path}")
        sys.exit(1)

    prompt = compile_skill_to_prompt(skill_path)
    print(f"编译完成: {len(prompt)} chars")
    print("=" * 50)
    print(prompt)
