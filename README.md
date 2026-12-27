# AI 学习路线图

**沿一条清楚的主线，从基础走到可交付的 AI 项目。**

以应用项目为主线，穿插必要原理：先知道一个概念解决什么问题、与相邻概念有什么区别，再选择资料、做练习、检查结果。已有 Python 基础可以从文档问答与工具调用开始，零基础可以先走 [实践路线](ROADMAP.md)。

这份路线包含学习顺序、技术知识地图和项目练习。首页主图表示建议的学习顺序；更完整的能力关系放在折叠图与节点文档中。已有基础可以跳过相应阶段，选修支线按任务需要补充。

## 技术路线总览

[![AI 技术路线图：中间八个阶段依次连接，左侧为对应知识，右侧为练习或选修，虚线表示按需拓展。](assets/ai-knowledge-map.png)](assets/ai-knowledge-map.svg)

[打开 SVG 矢量版](assets/ai-knowledge-map.svg) · [查看绘图源码](scripts/render_knowledge_map.py) · [阅读节点详解](KNOWLEDGE_MAP.md)

先沿中间主线选择当前阶段，再查左侧需要补的知识，完成右侧的练习。微调、MCP、多智能体等属于按需拓展，不必在第一个项目之前全部学完。各节点的解释与资料放在正文中。

<details>
<summary>查看技术概念关系图（可编辑 Mermaid）</summary>

```mermaid
flowchart TD
    L["LLM / Transformer：模型基础"] --> P["Prompt Engineering：组织任务指令"]
    L --> R["RAG：引入外部证据"]
    L --> F["Fine-tuning / LoRA：适配模型参数"]
    L --> T["Tool Calling：提出工具请求"]
    T --> A["Workflow / Agent：组织行动"]
    M["MCP：规范外部连接"] -. 可用于工具接入 .-> T
    C["Context Engineering：管理可用信息"] --> P
    C --> R
    C --> A
    S["Agent Skills：封装任务流程"] -. 按需加载 .-> A
    A --> MA["Multi-Agent：分工与协作"]
    H["Harness Engineering：运行、约束与恢复"] --> A
    H --> MA
    H -. 阅读系统案例 .-> O["OpenClaw / nanobot"]
    H --> E["评测、权限、状态记录与预算"]
```

</details>

主线文字版：编程与工程基础 → 大语言模型 → 提示与模型调用 → RAG → 工具调用 → Agent / Workflow → Harness 工程 → 项目交付。机器学习与数据实验可按项目需要穿插学习，详见 [原理支线](FOUNDATIONS.md) 和 [实践路线](ROADMAP.md)。

## 从问题进入知识点

| 当前遇到的问题 | 优先理解 | 配套练习 |
| --- | --- | --- |
| 模型没按要求输出 | Prompt、示例、输出约定 | 对同一任务比较两种提示与失败样本 |
| 回答缺少资料或出处 | RAG、检索、证据核对 | 做一个能引用原文的文档问答 |
| 稳定任务需要适配输出行为 | 评测、Fine-tuning、LoRA | 先定义数据和对照方案，再决定是否训练 |
| 需要计算、查询或写草稿 | Tool Calling、参数验证 | 让程序检查请求、执行工具、返回结果 |
| 要接不同来源的外部工具 | MCP、客户端与服务端 | 画出连接关系，追踪一次只读调用 |
| 某套任务步骤想重复使用 | Agent Skills | 给已有小项目整理一份可复用操作流程 |
| 多步任务中信息越来越乱 | Context Engineering | 比较全量输入与按需选材的回答证据 |
| 执行中断、失控或无法复盘 | Harness、状态与评测 | 检查超时、取消、恢复和执行记录 |
| 想理解完整应用如何组合能力 | OpenClaw、nanobot 源码 | 跟踪一条消息直到工具结果与最终回答 |

## 三种阅读方式

| 想做什么 | 入口 |
| --- | --- |
| 先建立概念之间的关系 | [知识节点详解](KNOWLEDGE_MAP.md) |
| 按项目顺序逐步学习 | [实践路线](ROADMAP.md) |
| 选一个小任务开始动手 | [项目练习与配套实验](PROJECTS.md) |
| 补 Python、数据与模型原理 | [原理支线](FOUNDATIONS.md) |
| 找原论文与官方资料 | [资源地图](RESOURCES.md) |
| 阅读完整 Agent 应用 | [源码阅读路线](CODE_READING.md) |
| 学习与 AI 协作的方法 | [协作方法](WORKFLOW.md) |
| 留下任务、理解与交付记录 | [任务单](templates/project-brief.md) · [学习记录](templates/learning-log.md) · [交付检查](templates/release-checklist.md) |

## 实践顺序

环境与版本管理 → 任务表达 → Python 文件与数据 → 资料整理 → 带出处的文档问答 → 工具调用与可控自动化 → 数据实验与选修微调 → 系统阅读与公开交付。

每完成一个项目，再补对应的原理。机器学习与深度学习支线可提前穿插，不要求先读完全部论文；Fine-tuning、多智能体与完整应用部署也不作为入门门槛。

## 怎样算学会

能解释关键数据流，能运行一个最小练习，能预测一个边界输入的结果，能展示一次失败并定位原因。课程学时、收藏数量和项目截图都不能单独证明这些能力。

路线中的练习是待实践的方案，模板复选框默认未完成，不代表已经实现的软件或已经达到的学习成果。按成果推进，不承诺固定天数掌握 AI。

基础练习可使用自编文本、合成数据与规则方法。涉及模型、API 或训练时，先确认依赖、资源和预算上限。个人学习记录、账号和真实数据保存在公开仓库之外。

## 来源与内容边界

技术话题的组织参考了一份 [公开 AI 应用技术串讲](https://oigi8odzc5w.feishu.cn/wiki/WBMfwiNkfi6uNFkRtXdcavDzn0e)，路线图的组织方式参考了 [roadmap.sh AI Engineer](https://roadmap.sh/ai-engineer) 与 [AI Agents](https://roadmap.sh/ai-agents)。本仓库的路线、解释、绘图、练习与模板为原创整理，没有复制参考页面的画板、截图或原文段落。各知识点的依据与阅读入口见 [资源地图](RESOURCES.md)。

外部资源遵循各自许可与使用条款。本仓库未为全部原创内容选择开放许可，公开可读不等于授予任意转载或再分发权限。

## 维护主图

PNG 与 SVG 由同一份绘图脚本生成。PNG 固定展示字体，SVG 可缩放和编辑；图中文字与详细说明对应。主图展示建议学习顺序，技术之间的全部关联请查节点文档。

在独立 Python 环境中安装绘图依赖，然后从仓库根目录运行：

```sh
python -m pip install -r requirements-viz.txt
python scripts/render_knowledge_map.py
```

脚本需要中文字体，支持 Windows 微软雅黑、常见 Noto CJK 安装位置及 macOS PingFang，也可使用 `--font`、`--bold-font` 指定字体。字体文件不随仓库分发。生成的 PNG 为 2560×3360，SVG 保留文字；修改节点后应同时重绘两种格式并检查可读性。
