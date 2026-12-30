<div align="center">

# VC 简报

### 五赛道硬科技与 AI 一级市场每日情报工作台

具身智能 · AI 网安 · AI gaming · AI infra · AI4S

**[在线阅读 brief.yucca.us.ci](https://brief.yucca.us.ci)** · [每日内容结构](#每日内容结构) · [工作台特性](#工作台特性) · [数据结构](#数据结构) · [本地运行与自托管](#本地运行与自托管)

[![Live Site](https://img.shields.io/badge/Live-brief.yucca.us.ci-0066dc?style=flat-square)](https://brief.yucca.us.ci)
[![Single File](https://img.shields.io/badge/frontend-single--file%20HTML-171717?style=flat-square)](#项目结构)
[![Tracks](https://img.shields.io/badge/tracks-5%20sectors-d97706?style=flat-square)](#覆盖赛道)
[![Theme](https://img.shields.io/badge/theme-light%20%2F%20dark-555555?style=flat-square)](#工作台特性)

</div>

<br>

**VC 简报**是一个面向早期科技投资人与行业研究者的每日情报静态站。它按固定结构追踪五个前沿赛道的**核心要点、一级市场融资、行业时事、前沿论文、一线观点与跨赛道信号**，所有条目保留原始出处与直达链接，并通过移动优先的工作台界面呈现。

> 在线访问：**[https://brief.yucca.us.ci](https://brief.yucca.us.ci)**（无需登录，桌面端与移动端浏览器直接阅读）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/preview-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/preview-light.png">
    <img alt="VC 简报桌面端工作台预览（自动适配深浅色模式）" src="docs/preview-light.png" width="100%">
  </picture>
</p>

---

## 覆盖赛道

每日持续追踪五个科技与 AI 细分方向，支持在页面中按单赛道一键过滤：

| 赛道 | 重点追踪范围 |
| --- | --- |
| **具身智能** | 人形与专用机器人本体、物理世界模型 / VLA、灵巧手与核心零部件、仿真评测环境、产业资本与量产交付 |
| **AI 网安** | 自动化攻防实践、AI 漏洞挖掘与安全运营、大模型与智能体安全治理、相关监管立法 |
| **AI gaming** | AI 原生游戏、生成式娱乐与互动短内容、可交互世界模拟、产品留存与商业化分发 |
| **AI infra** | 算力集群与推理芯片、互联 / 近存与存储架构、数据中心供电散热、模型推理与开发基础设施 |
| **AI4S** | AI 制药与生命科学、类器官与化学解析数据底座、干湿实验闭环、科学基础模型 |

---

## 每日内容结构

每期简报按六个固定板块组织，并在底部附带当期信源覆盖说明：

1. **要点**：当日跨赛道最核心的 5 条高密度提炼，用于快速建立全局判断。
2. **融资**：按赛道分组的国内外一级市场融资披露，结构化呈现**轮次、披露金额、投资方、业务简介与「团队 / 信号」点评**，并支持一键聚焦早期轮次。
3. **时事**：按赛道整理的产业动态、大厂动作、开源发布与监管变化，每条附独立「信号」拆解。
4. **论文**：精选前沿预印本（如 arXiv / Hugging Face Daily Papers），标注论文编号与投稿状态，每篇同时给出**内容总结**与**「对 VC 的观点」**。
5. **观点**：精选播客、深度复盘与一线从业者 / 投资人长文的核心判断提炼。
6. **信号**：当日跨赛道主线与最值得跟进的投资信号总览。
7. **信源覆盖说明**：位于页面底部的可折叠说明，如实记录当期国内媒体、海外媒体、微信公众号、X 聚合、论文、播客等信源通道的覆盖范围与缺失项。

---

## 工作台特性

整个前端基于单个原生 `index.html` 构建，无构建流程、无前端框架、无外部字体依赖与第三方追踪脚本：

- **双端自适应布局**：桌面端（`≥ 960px`）提供左侧 `244px` 吸顶控制栏与滚动联动章节导航；移动端采用紧凑吸顶顶栏、6 章节切换栏，并将「只看早期」固定在筛选栏右侧。
- **高频筛选与早期聚焦**：顶部三联概览直出「今日要点 / 融资披露 / 早期轮次」计数；支持按赛道筛选及开启「只看早期轮次」，状态栏实时反馈命中条数并支持一键重置。
- **高密度阅读控制**：支持往期期次切换、单条卡片按需展开 / 收起、整页一键展开或收起全部，以及按章节折叠。
- **深浅色主题**：默认跟随系统 `prefers-color-scheme`，支持手动切换并持久化保存在浏览器 `localStorage`。
- **桌面端键盘快捷键**：

| 快捷键 | 功能 |
| --- | --- |
| `1` – `6` | 快速跳转至对应章节（要点 / 融资 / 时事 / 论文 / 观点 / 信号） |
| `E` | 切换「只看早期轮次」筛选 |
| `D` | 切换深色 / 浅色模式 |

---

## 项目结构

```text
vc-brief/
├── index.html          # 单文件静态前端（内嵌全部 CSS / SVG / JS，直接读取同目录 data.json）
├── data.json           # 多期简报汇总数据（按日期倒序排列，最新一期在前）
├── build.py            # 将按日生成的 brief-YYYY-MM-DD.json 编译合并为 data.json
├── CNAME               # GitHub Pages 自定义域名配置（brief.yucca.us.ci）
├── docs/               # README 界面预览截图（深浅色主题）
└── README.md
```

---

## 数据结构

前端通过 `fetch('data.json')` 直接加载数据，无需任何后端服务。`data.json` 顶层为 `{ "issues": [...] }`，单期对象结构如下：

```json
{
  "date": "2026-12-29",
  "coverageNote": "当期各信源通道的覆盖情况与缺失说明（可选）",
  "highlights": [
    {
      "title": "要点标题",
      "sector": "具身智能",
      "body": "要点正文",
      "sourceName": "来源媒体",
      "sourceDate": "2026-12-28",
      "sourceUrl": "https://example.com/article"
    }
  ],
  "financing": [
    {
      "title": "公司名与本轮概述",
      "sector": "AI infra",
      "round": "Pre-A",
      "amount": "数亿元",
      "investors": "投资方列表",
      "body": "业务与团队背景",
      "detail": "投资视角下的关键信号（可选）",
      "detailLabel": "团队/信号",
      "sourceName": "来源媒体",
      "sourceDate": "2026-12-28",
      "sourceUrl": "https://example.com/deal"
    }
  ],
  "sectorNews": [
    {
      "title": "时事标题",
      "sector": "AI 网安",
      "body": "事件事实摘要",
      "detail": "对赛道格局的影响（可选）",
      "detailLabel": "信号",
      "sourceName": "来源媒体",
      "sourceDate": "2026-12-28",
      "sourceUrl": "https://example.com/news"
    }
  ],
  "papers": [
    {
      "title": "Paper Title",
      "sector": "具身智能",
      "meta": "arXiv:xxxx.xxxxx · 投稿日期 · 预印本，未同行评审",
      "body": "方法与核心实验结论总结",
      "detail": "面向 VC 视角的判断与壁垒分析",
      "detailLabel": "对 VC 的观点",
      "sourceName": "arXiv",
      "sourceDate": "2026-12-24",
      "sourceUrl": "https://arxiv.org/abs/xxxx.xxxxx"
    }
  ],
  "viewpoints": [
    {
      "title": "观点标题",
      "body": "核心观点摘要",
      "detail": "关键信号（可选）",
      "detailLabel": "信号",
      "sourceName": "来源作者或播客",
      "sourceDate": "2026-12-28",
      "sourceUrl": "https://example.com/post"
    }
  ],
  "signal": "当日跨赛道核心信号总览"
}
```

> `build.py` 会扫描按日命名的 `brief-YYYY-MM-DD.json` 并按日期倒序合并生成 `data.json`；若同日存在 `papers-YYYY-MM-DD.json`，则优先用其中的详细论文版本覆盖当日 `papers` 字段。未标注 `sector` 的观点条目在页面中默认归入「综合观点」。

---

## 本地运行与自托管

### 本地预览

仓库本身即完整静态站，无需安装任何依赖，启动本地静态服务即可访问：

```bash
git clone https://github.com/yunmyuki/vc-brief.git
cd vc-brief
python3 -m http.server 8765
```

打开 `http://127.0.0.1:8765/` 即可查看。

### 复用为自己的每日简报站

1. Fork 本仓库，移除或替换 `CNAME` 文件中的域名。
2. 按上述 Schema 维护你的 `data.json`（或调整 `build.py` 中的 `SRC` 源数据目录后运行 `python3 build.py`）。
3. 如需调整追踪赛道，同步修改 `index.html` 中的 `SECTORS` 数组与页脚说明即可。
4. 直接部署至 GitHub Pages、Cloudflare Pages、Vercel、Caddy 或任意静态文件服务器。

---

## 口径与说明

- **融资口径**：融资金额、估值与轮次均采自公司公告或公开媒体报道口径，未公开金额的项目统一标注为「未披露」。
- **早期轮次定义**：界面中「只看早期」默认匹配 `种子` / `天使` / `天使+` / `Pre-A` / `Pre-A+`（含 `Seed`）。
- **来源与免责**：每条内容均附原始来源与链接以便交叉核验，预印本论文默认标注未同行评审状态；本站内容仅作行业信息整理与研究参考，不构成任何投资建议。
