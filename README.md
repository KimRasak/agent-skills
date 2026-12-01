# Agent Skills

通用 AI Agent 技能集合 —— 覆盖学术检索、音视频处理、文档分析、本地 Agent 工具与高管汇报 PPT 图表生成。

兼容 Antigravity、Claude Code、Codex、Cursor、[OpenClaw](https://github.com/openclaw-ai) 等主流 AI Agent 与编辑器。

## Skills 一览

| Skill | 用途 | 数据源 | 需要 API Key |
|-------|------|--------|:---:|
| [academic-api-guide](academic-api-guide/) | 学术检索速查：关键词搜索、引用链、**年份过滤**（只看近几年） | [OpenAlex](https://openalex.org/) + [Semantic Scholar](https://www.semanticscholar.org/) + [arXiv](https://arxiv.org/) + 本机 scholar-crawler（Google Scholar） | 否（S2 有 key 更快） |
| [alphaxiv](alphaxiv/) | 获取热门/高赞 AI/ML 论文，支持分页 | [alphaxiv.org](https://www.alphaxiv.org/) | 否 |
| [hf-papers](hf-papers/) | 获取 Hugging Face 每日/每周/每月论文 | [huggingface.co/papers](https://huggingface.co/papers) | 否 |
| [citation-explorer](citation-explorer/) | 从种子论文出发，沿引用链发散探索研究话题，生成话题关系图谱 | [OpenAlex API](https://openalex.org/) (2.5亿+ 文献) | 否 |
| [bilibili-video-transcriber](bilibili-video-transcriber/) | 下载B站视频音频并用 Whisper 转录为文本，支持多GPU并行和说话人分离 | [Bilibili](https://www.bilibili.com/) + [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (GPU) + [pyannote.audio](https://github.com/pyannote/pyannote-audio) | 说话人分离需HF Token |
| [douyin-video-downloader](douyin-video-downloader/) | 从抖音分享链接（含混淆文字）解析并下载无水印视频 | [Douyin](https://www.douyin.com/) | 否 |
| [agent-session-inspector](agent-session-inspector/) | 本地 AI 编程助手（DeepSeek Harness / Codex / Antigravity）会话存储位置速查、检索与导出 | 本机 `~/.dsh` + `~/.codex` + `~/.gemini/antigravity` | 否 |
| [executive-ppt-diagrams](executive-ppt-diagrams/) | 生成白底高管汇报 PPT 流程图与指标对比看板（Python 手写矢量 SVG + Headless Chrome 2× 4K PNG 渲染） | 本机 Chrome + `ffmpeg` | 否 |

## 快速使用

### academic-api-guide — 学术检索 + 年份过滤

```bash
# Google Scholar 只看近 3 年（本机 scholar-crawler，验证码需人工过一次）
scholar-crawler -q "retrieval augmented generation" --recent 3 -p 2 --json

# OpenAlex 限定年份区间
curl -s "https://api.openalex.org/works?search=retrieval+augmented+generation&filter=publication_year:2023-2026&per_page=5"

# Semantic Scholar 限定年份
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=RAG&year=2023-2026&limit=5&fields=title,year"

# arXiv 没有年份参数：按提交日期排序后客户端过滤（见 SKILL.md §2）
```

用法速查全文：[academic-api-guide/SKILL.md](academic-api-guide/SKILL.md)

### alphaxiv — 热门论文

```bash
python3 alphaxiv/scripts/fetch_papers.py --sort Hot --limit 10
python3 alphaxiv/scripts/fetch_papers.py --sort Views --interval "7 Days"
```

### hf-papers — HuggingFace 每日论文

```bash
python3 hf-papers/scripts/hf_papers.py              # 今日论文
python3 hf-papers/scripts/hf_papers.py --date 2026-03-10  # 指定日期
```

### citation-explorer — 研究话题发散探索

```bash
# 搜索种子论文
python3 citation-explorer/scripts/scholar-search.py search "qwen vision language" --limit 5

# 以种子论文为中心，发散探索相关研究话题，生成可视化图谱
python3 citation-explorer/scripts/citation-explorer.py explore \
  --seed "10.48550/arXiv.2308.12966" \
  --depth 2 --max-papers 30 --strategy priority \
  --focus image vision generation multimodal \
  --exclude-topics medical healthcare biology \
  --render-graph topic_map.html
```

### bilibili-video-transcriber — B站视频转文字

```bash
# 1. 下载音频
yt-dlp -x --audio-format mp3 --audio-quality 0 \
  -o "output/%(title)s.%(ext)s" \
  "https://www.bilibili.com/video/BV1xxxxxxxxx/"

# 2. 多GPU 并行转录 + 说话人分离
python3 bilibili-video-transcriber/scripts/transcribe_audio.py "output/视频标题.mp3" \
  -o "output/视频标题.txt" -l zh --diarize --num-gpus 4
```

### douyin-video-downloader — 抖音视频下载

```bash
# 从分享文字下载
python3 douyin-video-downloader/scripts/douyin_download.py \
  "7.08 复制打开抖音，看看【xxx】的作品 https://v.douyin.com/aBcDeFg/"

# 从短链接下载
python3 douyin-video-downloader/scripts/douyin_download.py \
  "https://v.douyin.com/aBcDeFg/" -o my_videos/
```

### agent-session-inspector — 本地 Agent 会话检索与解析

```bash
# 列出 DSH / Codex / Antigravity 最近的本地会话
python3 agent-session-inspector/scripts/inspect_sessions.py list --tool all --limit 20

# 查看指定会话的用户提问与模型回复
python3 agent-session-inspector/scripts/inspect_sessions.py show <session-id-prefix>

# 跨工具全文搜索用户说过的关键词
python3 agent-session-inspector/scripts/inspect_sessions.py search "关键词" --user-only
```

### executive-ppt-diagrams — 高管汇报 PPT 流程图 & 指标看板

```bash
# 将矢量 SVG 渲染为 4K Retina PNG（自动转义裸 &、XML 校验、规避 Chrome 无头截图底部折行）
python3 executive-ppt-diagrams/scripts/render_svg_to_png.py diagram.svg diagram.png --width 1920 --height 1040 --scale 2
```

## 目录结构

```
agent-skills/
├── alphaxiv/
│   ├── SKILL.md
│   └── scripts/fetch_papers.py
├── hf-papers/
│   ├── SKILL.md
│   └── scripts/hf_papers.py
├── citation-explorer/
│   ├── SKILL.md
│   └── scripts/
│       ├── scholar-search.py       # OpenAlex 论文搜索
│       ├── citation-explorer.py    # 引用链发散探索引擎
│       └── render-graph.py         # 研究话题图谱渲染 (D3.js)
├── bilibili-video-transcriber/
│   ├── SKILL.md
│   └── scripts/
│       └── transcribe_audio.py     # faster-whisper GPU 音频转文字
├── douyin-video-downloader/
│   ├── SKILL.md
│   └── scripts/
│       └── douyin_download.py      # 抖音视频解析下载
├── agent-session-inspector/
│   ├── SKILL.md
│   └── scripts/inspect_sessions.py # DSH / Codex / Antigravity 会话解析与搜索
├── executive-ppt-diagrams/
│   ├── SKILL.md
│   ├── scripts/render_svg_to_png.py # SVG → 4K Retina PNG 无头渲染脚本
│   └── references/layout_patterns.md # 流程图 & 指标看板配色与网格规范
└── README.md
```

## 安装方式

每个 Skill 都是独立的，直接复制对应目录到你的 AI 工具的 skills 路径即可：

```bash
# Cursor
cp -r citation-explorer/ ~/.cursor/skills/citation-explorer/

# Claude Code
cp -r citation-explorer/ ~/.claude/skills/citation-explorer/

# Antigravity (全局)
cp -r executive-ppt-diagrams/ ~/.gemini/config/skills/executive-ppt-diagrams/

# OpenClaw Agent
python3 scripts/skill_manager.py add-remote \
  --agent zhongshu --name citation_explorer \
  --source https://raw.githubusercontent.com/KimRasak/agent-skills/main/citation-explorer/SKILL.md
```

所有 Skill 均无需 API Key。大部分零外部依赖（仅 Python 标准库），`bilibili-video-transcriber` 需要 `yt-dlp`、`ffmpeg` 和 `faster-whisper`。
