# 天机妙策局 (deep-research)

> **自进化 AI 深度研究团队**：从研究课题到高水准政企汇报材料与符合 UI 规范的演示文稿。通过 12 位三国谋士的多角色智能协同、多文体大纲自适应、严密的数据量化换算规约与闭环自进化机制，为政企及科研用户提供一站式深度调研与原生二进制 PPTX 演示文稿生成能力。

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License MIT">
  <img src="https://img.shields.io/badge/Type-Multi--Agent-blue.svg" alt="Type Multi-Agent">
  <img src="https://img.shields.io/badge/Format-PowerPoint%20PPTX-green.svg" alt="Format PowerPoint PPTX">
  <img src="https://img.shields.io/badge/AgentSkills-Standard-orange.svg" alt="AgentSkills Standard">
</p>

---

## 🌟 核心特性

- 👥 **12+1 多角色协同工作流**：内置由主理人**诸葛亮**、研究架构师**鲁肃**领衔的 12 人专业研究团队。同时在 Phase 2.5 可根据极度前沿或垂直课题，动态进化出第 13 位**特邀专家**挂载专属视角。
- 🎨 **默认品牌绿 UI 规范 PPT**：以 [核心 UI 设计规范 (ui-design-spec.md)](cross-platform/references/ui-design-spec.md)（品牌绿主题体系）为最高优先级 UI 规范。在未指定配色时默认以品牌绿（主色 `#027C76`、主品牌绿 `#07978D`、高亮 `#0FB886` 等）作为输出配色。
- 📐 **可视化与数据换算规约**：郭嘉和徐庶会严格核验所有量化数据，按来源单位换算展示金额，原表保留原值和精度（例如 `1,000.00元` / `15.50万元` / `2.06亿元`）。
- 🖥️ **原生二进制 PPTX 演示文稿生成**：报告总撰**陈琳**在 Phase 5 在具备 Node.js 和文件权限的宿主中编译 PptxGenJS 页面模块，交付可编辑的 `.pptx`。
- 🔄 **闭环自进化机制 (Self-Evolution)**：特设 `Phase 6：复盘与自我进化` 闭环。复盘提案先进入候选区，经确认后写入 [evolution_log.md](cross-platform/evolution_log.md)，下次运行按课题读取已确认条目。
- 💼 **多文体大纲自适应**：自动规划**深度研究报告**、**定期工作总结 (月/季/年报)**、**工作专项汇报**、**项目实施方案**、**专利交底书**和**学术论文**。

---

## 📂 项目结构

```text
deep-research/
├── cross-platform/          # 🔑 跨平台通用配置及 Prompt
│   ├── orchestrator.md      # 核心主控 Prompt (复制即用，已集成默认品牌绿与多配色支持)
│   ├── SKILL.md             # YAML Frontmatter 技能入口描述
│   ├── evolution_log.md     # 🛠️ 自进化规约日志
│   ├── MANUAL.md            # 📖 详细使用与提问手册
│   ├── references/          # 📚 核心设计与 API 指南
│   │   ├── ui-design-spec.md  # 🎨 核心 UI 设计规范 (品牌绿默认首推)
│   │   ├── design-system.md   # 设计系统规约 (间距、圆角与 5 大配色方案)
│   │   ├── slide-types.md     # 5类幻灯片排版模板与子类型
│   │   ├── pptxgenjs-api.md   # PptxGenJS API 编写教程
│   │   └── pitfalls.md        # 避坑与 QA 校验流程 (markitdown)
│   └── agents/              # 12 个三国谋士独立角色 Prompt
│
├── expert/                  # 插件包目录
│   └── tianji-my-expert.zip # WorkBuddy 专属专家面板插件包
│
├── skill/                   # 技能包目录
│   └── tianji-my-skill.zip  # 一键导入激活团队技能
│
├── examples/annual-report/  # 公开年报、证据与三页 PPTX 示例
├── compile.js               # PPTX 编译入口
├── scripts/                 # 检查与打包
├── README.md                # 本说明文件
└── package.json             # 依赖声明文件
```

---

## 🚀 快速启动

[v1.3.2 版本说明、附件清单与复现方式](docs/release-1.3.2.md)

| 使用环境 | 操作与可交付内容 | 验证范围 |
|---|---|---|
| Web 对话 | 复制[主控提示词](cross-platform/orchestrator.md)，附上研究问题及可用原文。可直接获得带证据编号的报告或分页稿。 | 单会话按阶段执行，联网、文件生成和交付取决于当前会话工具。 |
| AI IDE | 在一个独立项目中打开 `cross-platform/`，或把其中内容（含隐藏目录）放到目标项目根。已有项目规则可按需合并。 | 已检查仓库内文件引用；各客户端的自动加载、联网、并行与写入可在[适配说明](cross-platform/README.md)中核对。 |
| Skill 宿主 | 下载[技能包](skill/tianji-my-skill.zip)，通过宿主导入，或解压到技能目录，使 `tianji-my-skill/SKILL.md` 位于技能根。 | 发布检查会解包核对入口、规则、角色与参考文件。 |
| WorkBuddy | 可复制[主控提示词](cross-platform/orchestrator.md)使用。另提供[专家团包](expert/tianji-my-expert.zip)。 | 已在 macOS WorkBuddy 5.11.3 通过内置工具校验和注册，并完成两角色原生调度。 |

### 从年报原表复现一份成品

阅读[案例报告](examples/annual-report/report.md)，按文中编号查[证据表](examples/annual-report/evidence.json)，再打开[可编辑 PPTX](examples/annual-report/presentation.pptx)。案例聚焦中国移动有限公司 2024 年营业收入和归母净利润。

在仓库根目录安装 Node.js 22 与 Python 3 后执行：

```sh
npm ci
npm run example
npm test
```

默认产物为 `output/presentation.pptx`。自定义演示文稿可执行 `node compile.js <页模块目录> <输出.pptx>`。重新生成两份发布包使用 `npm run package`；测试会比较归档与源文件，并重新生成案例检查关键数字和图表。

---

## 📅 六阶段自进化工作流

1. **Phase 1：多维扫描调研**：贾诩（政策）、荀彧（成效）、周瑜（对标）、郭嘉（数据）、马钧（专利）五线并行调研，输出统一摘要。
2. **Phase 2：大纲/PPT 分页规划**：鲁肃基于扫描摘要规划章节或 10-15 页 PPT 分页演示大纲（预设排版结构）。
3. **Phase 2.5：特邀专家进化**：评估课题深度，动态进化出第 13 位专家。
4. **Phase 3：单页 Slide 撰写与循环审稿**：对应角色撰写 -> 徐庶进行 8 维质量与 UI 规范审稿 -> 曹植精准修订（最多 3 轮）。
5. **Phase 4-5：对策部署与最终交付**：司马懿输出路线图 -> 陈琳总撰并发布普通文本或原生 PPTX 演示文稿（默认使用品牌绿规范配色）。
6. **Phase 6：复盘与自我进化**：诸葛亮复盘总结，提炼新规约并经确认后记入 `evolution_log.md` 中。

---

## 🎨 PPT 配色方案

在进行 PPT 渲染时，默认首推符合 UI 规范的**品牌绿**。为了满足多样化需求，您也可以在指令中指定使用其他优秀配色方案：

| 配色名称 | 触发词 | 风格 / 特点 | 适用场景 |
|---------|-------|------------|---------|
| **品牌绿 (默认)** | 品牌绿 / 绿色主题 | 专业、稳健、双碳科技 | 大型央企相关汇报、绿色发展、政企合作 |
| **商务权威** | 商务 / 经典 / 深蓝 | 正式、经典、深蓝背景 | 年度报告、财务分析、企业介绍 |
| **科技之夜** | 科技 / 暗黑 / 数字化 | 深邃、极客、高对比度黄蓝 | 数字化转型、前沿技术发布、新能源 |
| **生态自然** | 生态 / 环保 / 乡村振兴 | 大地暖色、生态绿、护眼 | 农业科技、绿色生态保护、历史文化 |
| **白金奢华** | 高端 / 咨询 / 金融 | 极简白金底、科技蓝点缀 | 高端咨询报告、智囊团研究、金融科技 |

---

## ⚖️ 许可与致谢

- 本团队生成的研究工作流使用 AI 辅助生成内容，重要决策请经过专业人员核验确认。
- 本项目部分能力参考了以下开源项目，详见 [`cross-platform/ATTRIBUTION.md`](cross-platform/ATTRIBUTION.md)：
  - [skills-minimax (pptx-generator)](https://github.com/MiniMax-AI/skills) (MIT 许可) — 提供了 PptxGenJS 模块化与 Slide 分类设计灵感。
  - [patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill) (MIT 许可) — 提供了专利工程师交底书的格式框架。
