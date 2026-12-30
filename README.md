# ExamForge

一套面向理工科期末复习的 **AI Agent Skill**：把分散的**原版课件 PDF、课堂实拍照片、多轨复习录音、同学整理资料与往年回忆考点**，按严格溯源与自动化质检流程整理为可打印、可侧边对照、可交互自测的复习套件。

## 解决的核心痛点

1. **漏页与范围误判**：单机位实拍容易漏拍快速翻页；单轨远场录音容易误听否定表述（如「会考 / 不会考」）。
2. **文档模板感过重**：避免“模块 / 热力表 / T0-T1 / 彩色提示框 / 考前自查清单”等攻略化写法，输出素净高校讲义风 Word。
3. **模拟卷冗余或失真**：拆分出零冗余信息的纯试卷 PDF 与独立答案 PDF（无姓名学号横线、得分表、虚线大空格），全量纳入用户提供的回忆考点。
4. **图解网页浮于表面**：以纯工程/学科写实陈述体编写单文件离线交互 HTML，禁用口语比喻，内置出处页码、原表、公式、分步 SVG、实时计算器与遮罩自测板。
5. **大体积 PPT 不便对照**：同步导出只读预览 PDF，便于在编辑器或浏览器侧边栏把 **PDF 课件** 与 **交互 HTML** 并排打开、对照页码提问。

## 工作流总览

```text
原始素材（原版课件 PDF / 多机位实拍 / 录音 / 参考资料 / 往年回忆）
   │
   ├─ 1. 归档与考情清单（来源分级 + 授课时长权重 + 明确不考项隔离）
   ├─ 2. 复习 PPTX 还原 + 侧边 PDF 预览（页脚锚点对齐 + 补漏页 + 纯原封面 + 全局扉页 + 矢量星标 + 零备注）
   ├─ 3. 考点小结 DOCX（素净宋体 + 三线表 + 教材原例 + 去模板味）
   ├─ 4. 模拟题双 PDF（极简纯试卷 + 独立答案与矢量示意图，全量覆盖回忆考点）
   ├─ 5. 离线交互 HTML（写实陈述、零比喻、原表 / MathML / 分步 SVG / 实时计算器 / 遮罩自测）
   └─ 6. 自动化 QA（静态正则审计 + Playwright 双端核验 + PPTX 线级防遮挡扫描 + 清理归档）
```

`examforge` 可直接供 **Codex / Antigravity** 等支持 `SKILL.md` 的 Agent 使用。

## 目录结构

```text
examforge/
├── SKILL.md                                   # Skill 触发说明与六阶段主流程
├── references/
│   ├── source-triage-and-deck.md              # 来源权威分级、否定词复核、PPTX 还原与侧边 PDF 预览规范
│   ├── summary-docx-style.md                  # 素净学术讲义风 DOCX 排版规范
│   ├── split-mock-exam-pdf.md                 # 极简纯试卷 + 独立答案双 PDF 规范
│   ├── interactive-html-guide.md              # 写实工程风离线单文件交互 HTML 规范
│   └── qa-checklist.md                        # 自动化与目检验收清单
├── scripts/
│   ├── audit_html.py                          # HTML 静态核验（LaTeX / 下划线 / 禁用比喻 / 不考项 / JS 语法）
│   ├── playwright_check.py                    # Chrome Playwright 交互点击、双端溢出与截图核验
│   └── verify_pptx_overlay.py                 # PPTX 全幅比例、零备注与正文遮挡线级扫描
├── templates/
│   └── exam-scope-manifest.example.json       # 通用考情与范围清单模板
├── LICENSE                                    # MITNC-1.0
└── README.md
```

## 快速安装

### Antigravity / Gemini
```bash
git clone https://github.com/xiangshang2004/examforge.git ~/.gemini/config/skills/examforge
```

### Codex
```bash
git clone https://github.com/xiangshang2004/examforge.git ~/.codex/skills/examforge
```

## 脚本独立运行示例

```bash
# 1. 静态检查交互式 HTML（零裸 LaTeX / 下划线 / 禁用比喻 / JS 语法）
python scripts/audit_html.py path/to/study_guide.html --exclude "某不考公式" --exclude "某不考知识点"

# 2. 用 headless Chrome 点击全部交互按钮、检测桌面/390px 移动端溢出并导出截图
python scripts/playwright_check.py path/to/study_guide.html --out-dir ./qa_out

# 3. 检查还原 PPTX 的全幅比例、演讲者备注数量、星标页数与遮挡风险
python scripts/verify_pptx_overlay.py path/to/review_deck.pptx --min-overlay-y-pt 518
```

依赖：`python-pptx`、`PyMuPDF` (`fitz`)、`playwright`（使用系统 Chrome `channel="chrome"` 或内置 Chromium）、`node`（用于 `node --check` 校验内联 JS）。

## English Summary

`examforge` is an open-source Agent Skill (`SKILL.md`) for turning STEM lecture PDFs, classroom photos, multi-track review audio, classmate notes, and recalled past-exam topics into verified deliverables: a reconstructed review `.pptx` paired with a lightweight read-only `.pdf` for side-pane viewing, a plain academic `.docx` summary, a minimal question-only `.pdf` with a standalone answer `.pdf`, and a literal, metaphor-free, offline single-file interactive `.html` study guide designed to sit side-by-side next to the slide PDF.

## License

`LicenseRef-MITNC-1.0` — see [LICENSE](LICENSE) for full terms. Copyright (c) 2026 xiangshang2004.
