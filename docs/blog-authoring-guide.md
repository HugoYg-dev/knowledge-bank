# 博客编写、配图与交互式可视化产出指南

本指南服务于**个人知识库（`knowledge-bank`）生产侧**，规范对外博客在 `raw/out-blogs/` 的撰稿、审查、配图、Archify 可视化 HTML 生成及资产归档流程。

> **单向管线职责划分**：
> - **`knowledge-bank`（生产与审查）**：在 `raw/out-blogs/` 撰稿、调用 `.agents/skills/`（`human-writing`、`mp-article-writor`、`archify`、`obsidian-excalidraw-cli`）润色与配图、归档定稿资产至 `assets/` 并审查提交。
> - **`blog`（同步与发布）**：运行 `pnpm sync:kb`（`blog/scripts/sync_kb.py`）自动拉取文章、配图与可视化 HTML，构建并发布至 GitHub Pages / 博客园（详见 `blog/docs/sync-and-deploy.md`）。

---

## 1. 上游目录约定（唯一事实源）

```text
knowledge-bank/
├── raw/out-blogs/<文章标题>.md          # 对外发布文章唯一权威源文件
├── assets/<配图>.png                    # 文章引用的本地静态配图
├── assets/explainers/<slug>.html        # Archify 生成的独立可视化 HTML 定稿
└── .archify/                            # Archify 临时工作目录（已 gitignore，不提交）
```

### 强约束

1. **禁止只改下游 `blog`**：`blog/scripts/sync_kb.py` 以 `raw/out-blogs/` 的文件 SHA-256 为准单向覆盖 `blog/src/content/posts/`，直接修改下游会在下次同步时丢失。
2. **禁止在 `raw/out-blogs/` 存放非文章文件**：`sync_kb.py` 会扫描 `raw/out-blogs/` 下全部 `*.md` 与 `*.mdx` 并同步发布。草稿请在 Frontmatter 设置 `draft: true`；说明文档请放在 `docs/`。

---

## 2. 文件命名与 Frontmatter 规范

### 2.1 文件名即文章标题

`sync_kb.py` 会强制将目标博客 Frontmatter 的 `title` 设为源文件名（不含扩展名），确保：

> **知识库文件名 == 博客文件名 == 页面展示标题**

因此请在一开始就定好清晰的标题文件名（例如 `决策模型（一）给语言模型装一个动态分类头.md`），避免上线后频繁改名导致 URL Slug 和 giscus 评论映射（按 `pathname`）失效。

### 2.2 Frontmatter 标准模板

```yaml
---
title: 文章标题（与文件名保持一致）
author:
- '[[Hugo Yang]]'
published: 2026-12-01
updated: 2026-12-01
created: 2026-12-01
draft: false
description: 一句话概括文章核心内容与技术看点（用于卡片简介与页面 Meta 描述）
tags:
- 决策模型
category: 技术深度
---
```

字段说明：

| 字段 | 必填 | 说明 |
| :--- | :--- | :--- |
| `title` | 是 | 同步时强制与源文件 `stem` 对齐 |
| `published` / `created` | 是 | `YYYY-MM-DD`；未填时回退为文件修改时间 |
| `updated` | 推荐 | 修订文章或补充可视化页面链接后更新为当天日期 `YYYY-MM-DD` |
| `description` | 推荐 | 文章摘要，用于列表预览与 SEO |
| `tags` | 推荐 | **严禁与本库 `tags.json` 重合**（见 §2.3） |
| `category` | 否 | 分类标签（如 `技术深度`） |
| `draft` | 否 | 默认 `false`；设为 `true` 时不参与博客生产构建与博客园分发 |
| `image` / `lang` | 否 | 可选封面图路径 / 语言标识 |

### 2.3 标签隔离与白名单纪律

博客标签体系与知识库 `tags.json` 严格隔离：

- `sync_kb.py` 会读取本库根目录的 `tags.json`，**自动过滤所有与知识库重合的标签**（如 `LLM/inference`、`AI-Agent/tool-calling`、`MachineLearning`、`CaseStudy` 等）。
- **当前博客标签白名单**（定义于 `blog/AGENTS.md`）：`["决策模型", "知识库治理"]`。
- 撰稿时请确保使用白名单标签或留空 `tags: []`；若需新增博客标签，需同步更新 `blog/AGENTS.md` 的白名单。

---

## 3. 正文编写与媒体规范

### 3.1 写作要求

1. **标题去重**：源文正文开头可保留 `# 文章标题` 便于在 Obsidian 阅读；`sync_kb.py` 会自动移除首个与 `title` 一致或包含的一级标题。
2. **首段摘要**：博客站通过 `remark-excerpt` 提取正文的**第一个普通段落（`paragraph`）**作为首页预览摘要，请把开篇导语写成完整凝练的自然段，勿把图片或提示框放于首段之前。
3. **参考实体超链接**：参考来源中出现的项目、论文、模型、工具、团队或作者，在正文**第一次出现时**须附超链接（遵循 `blog/AGENTS.md`）。
4. **领域术语**：常见 AI 领域术语直接使用英文原文（如 `LoRA`、`Softmax`、`KV Cache`、`WebGPU`），无需强行翻译。
5. **公式与代码块**：支持 KaTeX 行内（`$...$`）和块级（`$$...$$`）公式与标准 fenced code block；同步脚本均会跳过代码区与行内反引号。

### 3.2 图片、双链与提示块

- **本地配图**：存入 `assets/`（如 `assets/example.png`），正文用 `![图注](../../assets/example.png)` 或 `![[example.png|图注]]`。同步时会自动复制并重写为 `/posts/assets/example.png`，分发博客园时自动上传图床。
- **公网外链图**：保留 `![图注](https://...)`；若第三方图床存在防盗链风险，关键图示建议落盘至 `assets/`。
- **WikiLinks**：正文中残余的 `[[页面|别名]]` 或 `[[页面]]` 会在同步时自动解链为普通文本，建议撰稿时直接写成纯文本或标准外链。
- **站内文章互链**：使用根相对路径 `[文章标题](/posts/<slug>/)`（`sync_cnblogs.py` 会自动补全 `https://hugoyg-dev.github.io` 域名）。
- **提示块兼容**：推荐使用通用加粗引用块 `> **提示标题**：...`，在 Obsidian、Fuwari 博客与博客园渲染均保持一致，同时避免被抓为首段摘要。

---

## 4. Archify 交互式可视化页面产出流程

所有可视化页面均在本仓库完成生成与定稿，由 `sync_kb.py` 自动搬运至 `blog/public/explainers/<slug>/index.html`：

1. **生成页面**：在 `knowledge-bank` 下调用 `.agents/skills/archify/`（支持 `explainer` 或原生架构图），中间产物默认位于 `.archify/`（已在 `.gitignore` 中排除）。
2. **归档定稿 HTML**：将通过校验的最终单文件 HTML 复制并命名为：
   - `assets/explainers/<slug>.html`（推荐，`<slug>` 仅使用字母、数字、`-`、`_`、`.`）
   - 或 `assets/explainers/<slug>/index.html`
3. **正文插入引用**：在 `raw/out-blogs/<文章>.md` 导读末尾（第一个 `---` 前）插入根相对路径链接：

   ```markdown
   > **配套交互式图解**：本文涉及的……已整理为独立可视化页面，可点击打开 [《可视化页面标题》](/explainers/<slug>/)。
   ```

   并更新 Frontmatter 的 `updated: YYYY-MM-DD`。

---

## 5. 发布前审查与触发下游同步

在 `knowledge-bank` 完成撰稿、配图与人工审查后，执行以下步骤：

```bash
# 1. 知识库健康检查（确认无异常）
cd /Users/ZHao/WorkSpace/knowledge-bank
uv run scripts/vault_lint.py lint

# 2. 提交并推送 knowledge-bank（包含 raw/out-blogs/、assets/、assets/explainers/）
git status
git add "raw/out-blogs/<文章>.md" assets/
git commit -m "docs(out-blogs): 新增/更新《<文章标题>》"
git push origin main

# 3. 切到 blog 执行单向同步、构建校验并推送上线
cd /Users/ZHao/WorkSpace/blog
pnpm sync:kb
pnpm check && pnpm build
git add . && git commit -m "docs(posts): 同步《<文章标题>》" && git push origin main
```
