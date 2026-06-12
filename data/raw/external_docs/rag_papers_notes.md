# RAG 相关论文知识笔记

本文件整理几篇与本项目相关的 RAG 论文，用于扩展知识库和课程设计报告写作。内容以论文摘要和工程启发为主，便于本地 RAG 系统检索。

## 1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

来源：<https://arxiv.org/abs/2005.11401>

作者：Patrick Lewis 等。

年份：2020。

论文意义：这是 RAG 方向的经典基础论文之一。论文提出把参数化记忆和非参数化记忆结合起来。参数化记忆指预训练生成模型中的知识，非参数化记忆指外部可检索知识库，例如 Wikipedia 的稠密向量索引。

核心思想：模型在生成答案前先通过神经检索器访问外部知识，再将检索到的文档用于生成。这样可以缓解大模型无法及时更新知识、缺少出处依据、在知识密集型任务上表现不足等问题。

论文对比了两类 RAG 形式：一种是在整个生成序列中使用同一组检索片段，另一种是在生成不同 token 时可以使用不同片段。论文实验表明，RAG 在开放域问答等知识密集型任务上可以超过只依赖参数记忆的生成模型。

对本项目的启发：本项目的本地知识库、Embedding、ChromaDB 和 Ollama 生成模型，正是这一思想的简化工程实现。区别在于本项目不做端到端训练，而是在推理阶段通过检索片段增强 Prompt。

## 2. Retrieval-Augmented Generation for Large Language Models: A Survey

来源：<https://arxiv.org/abs/2312.10997>

作者：Yunfan Gao 等。

年份：2023，2024 年修订。

论文意义：这是一篇系统性的 RAG 综述。论文认为大语言模型虽然能力强，但仍面临幻觉、知识过时、推理过程不透明和不可追踪等问题。RAG 通过引入外部数据库知识，提高生成内容的准确性和可信度。

论文将 RAG 范式归纳为 Naive RAG、Advanced RAG 和 Modular RAG。Naive RAG 对应最基础的检索后生成流程；Advanced RAG 会加入查询改写、检索优化、重排序、上下文压缩等增强技术；Modular RAG 则把检索、生成、增强等能力拆成更灵活的模块。

论文强调 RAG 框架的三个基础环节：retrieval、generation 和 augmentation。也就是说，不能只关注生成模型，还要关注检索质量和上下文组织方式。

对本项目的启发：当前系统属于 Naive RAG 或基础 RAG。后续优化可以围绕 Advanced RAG 展开，例如增加问题改写、检索结果重排序、引用命中率评测和回答可信度检查。

## 3. Retrieval-Augmented Generation for AI-Generated Content: A Survey

来源：<https://arxiv.org/abs/2402.19473>

作者：Penghao Zhao 等。

年份：2024。

论文意义：这篇综述从 AIGC 角度讨论 RAG。它指出 AIGC 面临知识更新、长尾数据、数据泄漏、训练成本和推理成本等问题，RAG 可以通过从外部数据存储检索相关对象来增强生成过程。

论文不只关注文本问答，还讨论了跨模态和多任务场景中的 RAG 应用，例如图像、视频、多模态内容生成等。

对本项目的启发：虽然本项目目前只处理文本型专业文档，但 RAG 思想可以扩展到多模态资料。课程报告可以说明本项目先实现文本 RAG，未来可以扩展到图文混合知识库。

## 4. A Comprehensive Survey of Retrieval-Augmented Generation (RAG): Evolution, Current Landscape and Future Directions

来源：<https://arxiv.org/abs/2410.12837>

作者：Shailja Gupta、Rajesh Ranjan、Surya Narayan Singh。

年份：2024。

论文意义：这篇综述从 RAG 的演化、当前格局和未来方向出发，讨论 RAG 如何把检索机制与生成模型结合起来，提升知识密集型任务的准确性。

论文关注的挑战包括可扩展性、偏见、伦理风险、鲁棒性和不同应用领域中的部署问题。

对本项目的启发：课程设计除了展示系统能运行，也可以讨论局限性。例如知识库质量会影响答案质量，检索结果可能带来偏见，模型可能仍然编造，自动评分不能完全代替人工评价。

## 5. Searching for Best Practices in Retrieval-Augmented Generation

来源：<https://arxiv.org/abs/2407.01219>

作者：Xiaohua Wang 等。

年份：2024。

论文意义：这篇论文关注 RAG 工程实践中的最佳组合。RAG 工作流通常包含多个步骤，每个步骤都有多种实现方式，因此系统效果不仅取决于模型，也取决于检索、切分、重排序、上下文组织和生成策略的组合。

论文指出 RAG 能整合最新信息、缓解幻觉、提升专业领域回答质量，但复杂实现和响应时间也是实际部署中的问题。

对本项目的启发：本项目当前优先选择简单稳定的流程，是为了降低本地运行和迁移成本。后续优化时可以对比不同 Top-K、chunk size、Prompt 和检索策略，观察准确率与耗时之间的平衡。

## 6. FlashRAG: A Modular Toolkit for Efficient Retrieval-Augmented Generation Research

来源：<https://arxiv.org/abs/2405.13576>

作者：Jiajie Jin 等。

年份：2024，2025 年修订。

论文意义：FlashRAG 是面向 RAG 研究的模块化工具包。论文指出，RAG 流程复杂，缺少统一实现框架会让不同方法难以复现和比较。

FlashRAG 提供模块化框架、多个高级 RAG 方法、基准数据集、预处理脚本和标准评测指标，目标是让研究者更高效地复现、比较和开发 RAG 方法。

对本项目的启发：本项目的 `evaluate.py` 可以看作一个简化版评测模块。虽然没有达到研究工具包的完整程度，但已经具备问题集、RAG/非 RAG 对比、耗时记录和自动评分等基础能力。

## 论文对本项目报告的总体价值

这些论文可以支撑课程设计报告中的理论背景、相关工作、系统设计依据和实验分析。

基础论文可以说明 RAG 的来源和核心思想。

综述论文可以说明 RAG 的发展阶段、典型模块、挑战和未来方向。

最佳实践与工具包论文可以说明为什么需要评测、为什么要比较不同配置，以及为什么本项目要记录响应时间和自动评分。
