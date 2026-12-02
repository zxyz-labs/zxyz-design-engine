# ZXYZ Design Engine · 智序前端设计引擎

![ZXYZ](assets/logo.png)

**Give AI a design process, not just a prompt.**

由成都智序云洲科技有限公司（ZXYZ Labs）发起的开放式 AI 前端设计工程工具链。不是 UI 组件库，也不是第三方 Skills 大合集：用独立可移植的原创工作流，把艺术指导、设计系统、工程实现、动效和浏览器验收串起来。

[English README](README.en.md) · [架构与路线图](docs/ARCHITECTURE.md) · [发布指南](docs/PUBLISH.md) · [贡献指南](CONTRIBUTING.md)

> v0.1.0 初始版本：7 个独立 Skills、设计模板、单页浏览器检查器、原创示例和 WorkBuddy 打包器。不是已经上线的市场产品；兼容性须在目标 Agent 实测。

## 安装（仓库公开后）

```sh
npx skills add zxyz-labs/zxyz-design-engine --skill zxyz-design-engine
```

也可从本地仓库运行 `npx skills add . --skill zxyz-design-engine`，按提示选择 Agent。按需安装专业模块，不必全装。默认不需要额外 Skill、API key 或 MCP。

| Skill | 功能 |
|---|---|
| zxyz-design-engine | 总入口、七阶段设计工程流程 |
| zxyz-creative-direction | 创意与艺术指导 |
| zxyz-design-system | 设计系统和语义令牌 |
| zxyz-frontend-composition | 布局与前端工程 |
| zxyz-motion-engineering | 动效及 WebGL 选型 |
| zxyz-visual-review | 浏览器验收与精修 |
| zxyz-ui-redesign | 保留功能的界面重构 |

示例请求：使用 zxyz-design-engine，为 AI 基础设施产品设计高科技官网。先制定视觉方案，再实现并截图验收；保留现有框架与业务逻辑。

## 工作流

```mermaid
flowchart LR
 A[Discover] --> B[Direct] --> C[Specify] --> D[Compose] --> E[Animate] --> F[Inspect] --> G[Refine]
 G -->|Issues| D
 G -->|Evidence| H[Human acceptance]
```

## 本地验证

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python scripts/validate.py
python -m http.server 4173 --bind 127.0.0.1 --directory examples/orbit-console
```

另开终端（同一虚拟环境）：

```sh
python skills/zxyz-design-engine/scripts/audit.py http://127.0.0.1:4173 --out artifacts/audit
```

示例为原创虚构产品 ORBIT，数据为模拟值，不含外部 CDN。报告仅覆盖单页浏览器启发式检查，不是自动审美评分或 WCAG 认证。

## WorkBuddy

```sh
python scripts/package_workbuddy.py --email YOUR_PUBLIC_COMPANY_EMAIL --org zxyz-labs
python scripts/validate.py
```

`dist/` 生成专家包和技能包。将占位邮箱替换为真实公司公开邮箱，确认组织名称后再上传 WorkBuddy 开放平台。详见发布指南。

## License

MIT（拟由公司作为版权主体发布，须由实际权利人确认）。第三方项目仅列为可选参考，不包含其源码或品牌资产。
