# 资源地图

[返回首页](README.md) · [知识节点](KNOWLEDGE_MAP.md) · [源码阅读](CODE_READING.md)

每个节点优先给一个理解入口和一个实践方向。先读当前项目需要的部分，避免把链接收藏当成学习进度。论文用于理解原始问题和方法；开发文档用于核对当前实现，两者承担不同任务。

## 模型、输入与知识

| 节点 | 原论文或官方入口 | 本阶段要回答的问题 |
| --- | --- | --- |
| LLM 与 Transformer | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | token、上下文与注意力在应用里分别影响什么？原论文的架构和当前使用的模型有哪些差别？ |
| Prompt Engineering | [Anthropic 上下文工程文章](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) 的提示与上下文区分 | 怎样把任务、示例、资料和输出要求安排清楚？先用自编短文做对照，不追求万能话术。 |
| Fine-tuning 与 LoRA | [LoRA 原论文](https://arxiv.org/abs/2106.09685) · [Hugging Face PEFT LoRA 说明](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) | 更新了哪些参数？任务与样本是什么？怎样与未适配模型比较？PEFT 的 main 文档随开发变化，实际使用时核对安装版本。 |
| RAG | [RAG 原论文](https://arxiv.org/abs/2005.11401) | 哪些外部证据进入了生成过程？当前应用与原论文的具体实现有什么不同？ |

## 工具、流程与系统

| 节点 | 官方入口或案例 | 本阶段要回答的问题 |
| --- | --- | --- |
| Tool Calling | [Claude 工具使用说明](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) | 工具请求在哪里产生、由谁检查与执行、结果如何返回？接口细节按所选服务的当前文档核对。 |
| MCP | [MCP 官方介绍](https://modelcontextprotocol.io/docs/getting-started/intro) | 连接了哪些客户端、服务端与外部能力？协议接入之后，授权在哪里落实？ |
| Workflow 与 Agent | [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [ReAct 原论文](https://arxiv.org/abs/2210.03629) | 下一步由固定程序还是模型选择？行动结果如何影响下一步？经典文章的工程观点与当前产品实现要分开看。 |
| Multi-Agent | [Anthropic 多智能体研究系统案例](https://www.anthropic.com/research/multi-agent-research-system) | 如何分工、传递信息和核验结果？这个案例的结论不能直接推广到自己的任务。 |
| Context Engineering | [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | 当前一步真正需要哪些指令、资料、工具描述和历史信息？ |
| Agent Skills | [Agent Skills 格式说明](https://agentskills.io/home) | 任务说明、脚本、参考与模板怎样封装并按需加载？ |
| Harness Engineering | [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 跨会话进度、环境、状态和验证怎样衔接？本路线把这些系统层工作归在 Harness 学习中。 |
| OpenClaw / nanobot | [OpenClaw 仓库](https://github.com/openclaw/openclaw) · [nanobot 仓库](https://github.com/HKUDS/nanobot) | 如何从入口追踪消息、模型调用、工具执行和状态？先阅读再决定是否运行。 |

## 按需补的基础

| 资源 | 用途 |
| --- | --- |
| [Python 中文教程](https://docs.python.org/zh-cn/3/tutorial/) | 按函数、控制流、数据结构、文件和异常等主题学习；完全零基础时配合小练习 |
| [Python venv 文档](https://docs.python.org/zh-cn/3/library/venv.html) | 理解环境隔离与重建，不将环境目录提交到 Git |
| [GitHub Hello World](https://docs.github.com/en/get-started/using-github/hello-world) | 实际练习仓库、分支、提交与 pull request |
| [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/) | 补数据、损失、简单模型与泛化概念 |
| [scikit-learn 常见问题与建议](https://scikit-learn.org/stable/common_pitfalls.html) | 检查预处理、切分与数据泄漏 |
| [PyTorch Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | 用小实验串起张量、数据、模型和优化 |

## 阅读与维护方式

每次带着一个项目问题阅读。先用自己的话写出解释，再改变一个小输入、预测并检查结果，最后记录一次解释失败的情形。初读论文可先关注问题、方法图、实验设置和限制，不必立即逐行推导。

上面的链接在本次修订时已访问核对，文档与源码仍会变化。运行代码前核对版本和当前官方要求；记录源码 commit，不使用旧文章里的代码行数、显卡配置、费用或接口参数作为当前事实。

路线组织参考：[公开 AI 应用技术串讲](https://oigi8odzc5w.feishu.cn/wiki/WBMfwiNkfi6uNFkRtXdcavDzn0e)。展示组织参考：[roadmap.sh AI Engineer](https://roadmap.sh/ai-engineer) 与 [AI Agents](https://roadmap.sh/ai-agents)。只借鉴路线与分支的组织思路，不复制它们的图片、节点布局或原文。此处只提供出处和学习指引，不转载外部课程、画板、字幕或评论全文。
