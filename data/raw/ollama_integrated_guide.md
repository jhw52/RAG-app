# Ollama 技术文档整合

来源：Datawhale Handy-Ollama 文档，原始导入文件已归档到 data/archived_raw/handy_ollama/。

本文档由原 data/raw/handy_ollama/ 下的多份 Markdown 自动合并，用于减少知识库文档数量并保持检索内容完整。

---

## 1. 01_handy-ollama_README

原始文件：handy_ollama/01_handy-ollama_README.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/README.md -->
<!-- 导入时间：2026-06-11 14:46:42 -->

<div align='center'>
    <img src="./images/header.svg" alt="alt text" width="100%">
    <h1>💻 handy-ollama 🦙 (🧪Beta公测版)</h1>
</div>

<div align="center">
  <img src="https://img.shields.io/github/stars/datawhalechina/handy-ollama?style=flat&logo=github" alt="GitHub stars"/>
  <img src="https://img.shields.io/github/forks/datawhalechina/handy-ollama?style=flat&logo=github" alt="GitHub forks"/>
  <img src="https://img.shields.io/github/issues/datawhalechina/handy-ollama?style=flat&logo=github" alt="GitHub issues"/>
  <img src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-brighgreen?style=flat&logo=github" alt="GitHub license"/>
<a href="https://datawhalechina.github.io/handy-ollama/"><img src="https://img.shields.io/badge/在线阅读-Online%20Reading-green?style=flat&logo=gitbook" alt="Online Reading"></a>
</div>

<div align="center">
  <h3>📚 从零开始实现 CPU 玩转大模型部署！</h3>
  <p><em>动手学 Ollama，快速实现大模型本地部署</em></p>
</div>

简体中文 | [English](README_en.md) 

> [!WARNING]
> 🧪 Beta 公测版本提示：教程主体已完成，正在优化细节，欢迎大家提 Issue 反馈问题或建议。

## 🎉官方收录

**2025.11.06，本项目被 Ollama 官方仓库收录，且是目前唯一的 Tutorial：https://github.com/ollama/ollama#tutorial**

## 🚀 项目简介
动手学 Ollama 教程，轻松上手实现大模型本地化部署，快速在本地管理以及运行大模型，让 CPU 也可以玩转大模型推理部署！

本教程涵盖从基础入门到进阶使用的全方位内容，并通过实际应用案例深入理解和掌握大模型部署以及应用技术。我们的教程提供清晰的步骤和实用的技巧，无论是刚刚接触大模型部署的小白，还是有一定经验的开发者，都可以从零开始学习 Ollama ，实现本地部署大模型以及相关应用。

本项目主要内容：

1. Ollama 介绍、安装和配置，包括在 macOS、Windows、Linux 和 Docker 下的安装与配置；
2. Ollama 自定义导入模型，包括从 GGUF 导入、从 Pytorch 或 Safetensors 导入、由模型直接导入、自定义 Prompt；
3. Ollama REST API，包括 Ollama API 使用指南、在 Python、Java、JavaScript 和 C++ 等语言中使用 Ollama API；
4. Ollama 在 LangChain 中的使用，包括在 Python 和 JavaScript 中的集成；
5. Ollama 可视化界面部署和应用案例，包括使用 FastAPI 和 WebUI 部署可视化对话界面，以及本地 RAG 应用、Agent 应用等。

**热忱欢迎感兴趣的同学或者开发者们 提出 issue 或者 提交 pull request，让我们一起完善这个项目！**

**我们坚信：每一位对大模型充满热情的学习者，都应该有机会探索和实践。无论你的编程语言背景如何，无论你的计算资源如何，我们都希望能帮助你使用个人 PC 实现大模型部署。 让我们携手打破技术壁垒，共同开启 LLM 探索之旅！**


目录结构说明：

      docs ---------------------- Markdown 文档文件
      notebook ------------------ Notebook 源代码文件以及部分 Python、Java 和 JavaScript 源文件 
      images -------------------- 图片

📖 在线阅读：https://datawhalechina.github.io/handy-ollama/


## 💡 立项理由
随着大模型的飞速发展，市面上出现了越来越多的开源大模型，但是许多模型的部署需要利用 GPU 资源，如何让大模型时代的红利普惠到每一个人，让每一个人都可以部署属于自己的大模型。Ollama 是一个开源的大语言部署服务工具，只需 CPU 即可部署大模型。我们希望通过动手学 Ollama 这一开源教程，帮助学习者快速上手 Ollama ，让每一位大模型爱好者、学习者以及开发者都能在本地部署自己的大模型，进而开发一些大模型应用，让大模型赋能千行百业！

## 🎯 项目受众
- 希望不受 GPU 资源限制，在本地运行大模型；
- 希望在消费级硬件上进行大模型有效的推理；
- 希望在本地部署大模型，开发大模型应用；
- 希望在本地管理大模型，让本地模型安全可靠。

## ✨ 项目亮点
本项目旨在使用 CPU 部署本地大模型，虽然目前已经有很多 LLM 相关的教程，但是这些教程中模型基本上都需要 GPU 资源，这对于很多资源受限的学习者不是很友好。因此，本项目通过动手学 Ollama ，帮助学习者快速上手本地 CPU 部署大模型。

## 📖 内容导航
| 章节                                                                          | 关键内容                      | 状态  |
|-----------------------------------------------------------------------------|---------------------------|-----|
| <strong>第一章 Ollama 介绍</strong>                                              |                           |     |
| [1.1 Ollama 介绍](C1/1.%20Ollama%20介绍.md)                                | 基础概念、核心特性                 | ✅   |
| <strong>第二章 Ollama 安装与配置</strong>                                           |                           | ✅   |
| [2.1 macOS 安装与配置](C2/1.%20Ollama%20在%20macOS%20下的安装与配置.md)             | macOS 安装、配置               | ✅   |
| [2.2 Windows 安装与配置](C2/2.%20Ollama%20在%20Windows%20下的安装与配置.md)         | Windows 安装、配置             | ✅   |
| [2.3 Linux 安装与配置](C2/3.%20Ollama%20在%20Linux%20下的安装与配置.md)             | Linux 安装、配置               | ✅   |
| [2.4 Docker 安装与配置](C2/4.%20Ollama%20在%20Docker%20下的安装与配置.md)           | Docker 安装、配置              | ✅   |
| <strong>第三章 自定义使用 Ollama</strong>                                           | 个性化使用                     | ✅   |
| [3.1 自定义导入模型](C3/1.%20自定义导入模型.md)                                      | 外部模型导入                    | ✅   |
| [3.2 自定义模型存储位置](C3/2.%20自定义模型存储位置.md)                                  | 存储路径更改                    | ✅   |
| [3.3 自定义在 GPU 中运行](C3/3.%20自定义在%20GPU%20中运行.md)                        | GPU 加速配置                  | ✅   |
| <strong>第四章 Ollama REST API</strong>                                        |                           |     |
| [4.1 Ollama API 使用指南](C4/1.%20Ollama%20API%20使用指南.md)                  | 调用规则、参数说明                 | ✅   |
| [4.2 Python 中使用 Ollama API](C4/2.%20在%20Python%20中使用%20Ollama%20API.md) | Python 调用                 | ✅   |
| [4.3 Java 中使用 Ollama API](C4/3.%20在%20Java%20中使用%20Ollama%20API.md)    | Java 调用                   | ✅   |
| [4.4 JavaScript 中使用 Ollama API](C4/4.%20在%20JavaScript%20中使用%20Ollama%20API.md) | JavaScript 调用             | ✅   |
| [4.5 C++ 中使用 Ollama API](C4/5.%20在%20C++%20中使用%20Ollama%20API.md)      | C++ 调用                    | ✅   |
| [4.6 Golang 中使用 Ollama API](C4/6.%20在%20Golang%20中使用%20Ollama%20API.md) | Golang 调用                 | ✅   |
| C# 中使用 Ollama API                                                           | C# 调用（待更）                 | 🚧  |
| Rust 中使用 Ollama API                                                         | Rust 调用（待更）               | 🚧  |
| Ruby 中使用 Ollama API                                                         | Ruby 调用（待更）               | 🚧  |
| R 中使用 Ollama API                                                            | R 调用（待更）                  | 🚧  |
| <strong>第五章 Ollama 在 LangChain 中的使用</strong>                                |                           |     |
| [5.1 Python 中的集成](C5/1.%20Ollama%20在%20LangChain%20中的使用%20-%20Python%20集成.md) | Python + LangChain 集成     | ✅   |
| [5.2 JavaScript 中的集成](C5/2.%20Ollama%20在%20LangChain%20中的使用%20-%20JavaScript%20集成.md) | JavaScript + LangChain 集成 | ✅   |
| <strong>第六章 Ollama 可视化界面部署</strong>                                         |                           |     |
| [6.1 FastAPI 部署可视化界面](C6/1.%20使用%20FastAPI%20部署%20Ollama%20可视化对话界面.md)      | FastAPI 部署                | ✅   |
| [6.2 WebUI 部署可视化界面](C6/2.%20使用%20WebUI%20部署%20Ollama%20可视化对话界面.md)          | WebUI 部署                  | ✅   |
| <strong>第七章 应用案例</strong>                                                   |                           |     |
| [7.1 搭建本地 AI Copilot 编程助手](C7/1.%20搭建本地的%20AI%20Copilot%20编程助手.md)          | 本地编程助手                    | ✅   |
| [7.2 Dify 接入本地模型](C7/2.%20Dify%20接入%20Ollama%20部署的本地模型.md)                  | Dify 集成本地模型               | ✅   |
| [7.3 LangChain 搭建本地 RAG 应用](C7/3.%20使用%20LangChain%20搭建本地%20RAG%20应用.md)    | LangChain + 本地 RAG        | ✅   |
| [7.4 LlamaIndex 搭建本地 RAG 应用](C7/4.%20使用%20LlamaIndex%20搭建本地%20RAG%20应用.md)  | LlamaIndex + 本地 RAG       | ✅   |
| [7.5 LangChain 实现本地 Agent](C7/5.%20使用%20LangChain%20实现本地%20Agent.md)   | LangChain + 本地 Agent      | ✅   |
| [7.6 LlamaIndex 实现本地 Agent](C7/6.%20使用%20LlamaIndex%20实现本地%20Agent.md) | LlamaIndex + 本地 Agent     | ✅   |
| [7.7 DeepSeek R1 + Ollama 本地 RAG](C7/7.%20使用%20DeepSeek%20R1%20和%20Ollama%20实现本地%20RAG%20应用.md) | DeepSeek R1 + 本地 RAG      | ✅   |
| ...                                                                         | ...                       | ... |

**_注：所有标记（待更新）的内容，以及其他相关的内容，热忱欢迎感兴趣的开发者们 提出 issue 或者 提交 pull request，让我们一起完善这个项目！_**

**想要深度参与的同学可以联系我们，我们会将你加入到项目的维护者中。**


## 🙏 致谢

### 核心贡献者

- [张友东](https://github.com/AXYZdong)（Datawhale成员）
- [林通](https://github.com/kjlintong)（Datawhale成员）
- [柴春阳](https://github.com/Springff)（内容创作者）
- [王莹莹](https://github.com/fuyueagain)（Datawhale成员）
- [曾鑫民](https://github.com/fancyboi999)（内容创作者）
- [娄天奥](https://github.com/lta155)（Datawhale成员）
- [杨卓](https://github.com/little1d)（内容创作者）
- [姜舒凡](https://github.com/Tsumugii24)（Datawhale成员）
- [曹越](https://github.com/rainsubtime)（内容创作者）
- [王晓亮](https://github.com/tomowang)（Datawhale成员）


### 特别感谢
- Ollama 官方仓库：https://github.com/ollama/ollama
- 感谢  [@Sm1les](https://github.com/Sm1les) 对本项目的帮助与支持
- 感谢所有为本项目做出贡献的开发者们 ❤️

<a href="https://github.com/AXYZdong/handy-ollama/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=AXYZdong/handy-ollama" />
</a>

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=datawhalechina/handy-ollama&type=Date)](https://star-history.com/#datawhalechina/handy-ollama&Date)

## LICENSE

<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="知识共享许可协议" style="border-width:0" src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey" /></a><br />本作品采用<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">知识共享署名-非商业性使用-相同方式共享 4.0 国际许可协议</a>进行许可。

---

## 2. 02_handy-ollama_C1_1._20Ollama_20_

原始文件：handy_ollama/02_handy-ollama_C1_1._20Ollama_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C1/1.%20Ollama%20介绍.md -->
<!-- 导入时间：2026-06-11 14:46:43 -->

# Ollama 介绍

## 一、Ollama 简介

>"Get up and running with large language models locally."

[Ollama](https://github.com/ollama/ollama) 仓库创建于 2023年6月26日，截至2024年8月，Ollama 经过了一年多的发展。相信在不久的未来，将会在越来越多的边缘端产品中看到大模型的身影。

什么是 Ollama ？正如 Ollama 官方仓库所说：本地启动并运行大型语言模型。

Ollama 是一个开源的大型语言模型服务工具，旨在帮助用户快速在本地运行大模型。通过简单的安装指令，用户可以通过一条命令轻松启动和运行开源的大型语言模型。 它提供了一个简洁易用的命令行界面和服务器，专为构建大型语言模型应用而设计。用户可以轻松下载、运行和管理各种开源 LLM。与传统 LLM 需要复杂配置和强大硬件不同，Ollama 能够让用户在消费级的 PC 上体验 LLM 的强大功能。

Ollama 会自动监测本地计算资源，如有 GPU 的条件，会优先使用 GPU 的资源，同时模型的推理速度也更快。如果没有 GPU 条件，直接使用 CPU 资源。

Ollama 极大地简化了在 Docker 容器中部署和管理大型语言模型的过程，使用户能够迅速在本地启动和运行这些模型。

## 二、Ollama 特点

- **开源免费**：Ollama 及其支持的模型完全开源且免费，用户可以随时访问和使用这些资源，而无需支付任何费用。
- **简单易用**：Ollama 无需复杂的配置和安装过程，只需几条简单的命令即可启动和运行，为用户节省了大量时间和精力。
- **支持多平台**：Ollama 提供了多种安装方式，支持 Mac、Linux 和 Windows 平台，并提供 Docker 镜像，满足不同用户的需求。
- **模型丰富**：Ollama 支持包括 DeepSeek-R1、 Llama3.3、Gemma2、Qwen2 在内的众多热门开源 LLM，用户可以轻松一键下载和切换模型，享受丰富的选择。
- **功能齐全**：Ollama 将模型权重、配置和数据捆绑成一个包，定义为 Modelfile，使得模型管理更加简便和高效。
- **支持工具调用**：Ollama 支持使用 Llama 3.1 等模型进行工具调用。这使模型能够使用它所知道的工具来响应给定的提示，从而使模型能够执行更复杂的任务。
- **资源占用低**：Ollama 优化了设置和配置细节，包括 GPU 使用情况，从而提高了模型运行的效率，确保在资源有限的环境下也能顺畅运行。
- **隐私保护**：Ollama 所有数据处理都在本地机器上完成，可以保护用户的隐私。
- **社区活跃**：Ollama 拥有一个庞大且活跃的社区，用户可以轻松获取帮助、分享经验，并积极参与到模型的开发和改进中，共同推动项目的发展。

## 三、支持的模型

Ollama 支持的模型库列表 [https://ollama.com/library](https://ollama.com/library 'ollama model library')。

下面是一些受欢迎的模型：

|      Model       |    Tag    | Parameters | Size  | Download                            |
|:----------------:|:---------:|:----------:|:-----:|-------------------------------------|
|   DeepSeek-R1    |     -     |     7B     | 4.7GB | `ollama run deepseek-r1`            |
|   DeepSeek-R1    |     -     |    671B    | 404GB | `ollama run deepseek-r1:671b`       |
|    Llama 3.3     |     -     |    70B     | 43GB  | `ollama run llama3.3`               |
|    Llama 3.2     |     -     |     3B     | 2.0GB | `ollama run llama3.2`               |
|    Llama 3.2     |     -     |     1B     | 1.3GB | `ollama run llama3.2:1b`            |
| Llama 3.2 Vision |  Vision   |    11B     | 7.9GB | `ollama run llama3.2-vision`        |
| Llama 3.2 Vision |  Vision   |    90B     | 55GB  | `ollama run llama3.2-vision:90b`    |
|    Llama 3.1     |     -     |     8B     | 4.7GB | `ollama run llama3.1`               |
|    Llama 3.1     |     -     |    405B    | 231GB | `ollama run llama3.1:405b`          |
|     Gemma 2      |     -     |     2B     | 1.6GB | `ollama run gemma2:2b`              |
|     Gemma 2      |     -     |     9B     | 5.5GB | `ollama run gemma2`                 |
|     Gemma 2      |     -     |    27B     | 16GB  | `ollama run gemma2:27b`             |
|     mistral      |     -     |     7b     | 4.1GB | `ollama run mistral:7b`             |
|       qwen       |     -     |    110b    | 63GB  | `ollama run qwen:110b`              |
|      Phi 4       |     -     |    14B     | 9.1GB | `ollama run phi4`                   |
|    codellama     |   Code    |    70b     | 39GB  | `ollama run codellama:70b`          |
|      qwen2       |     -     |    72b     | 41GB  | `ollama run qwen2:72b`              |
|      llava       |  Vision   |     7b     | 4.7GB | `ollama run llava:7b`               |
| nomic-embed-text | Embedding |    v1.5    | 274MB | `ollama pull nomic-embed-text:v1.5` |



<details>
  <summary>所有支持的模型（数据统计至2024.8.2）。 </summary>

|          Model           |    Tag    | Parameters | Size  | Download                                  |
|:------------------------:|:---------:|:----------:|:-----:|-------------------------------------------|
|         llama3.1         |     -     |    405b    | 231GB | `ollama run llama3.1:405b`                |
|         llama3.1         |     -     |    70b     | 40GB  | `ollama run llama3.1:70b`                 |
|         llama3.1         |     -     |     8b     | 4.7GB | `ollama run llama3.1:8b`                  |
|          gemma2          |     -     |    27b     | 16GB  | `ollama run gemma2:27b`                   |
|          gemma2          |     -     |     9b     | 5.4GB | `ollama run gemma2:9b`                    |
|          gemma2          |     -     |     2b     | 1.6GB | `ollama run gemma2:2b`                    |
|       mistral-nemo       |     -     |    12b     | 7.1GB | `ollama run mistral-nemo:12b`             |
|      mistral-large       |     -     |    123b    | 69GB  | `ollama run mistral-large:123b`           |
|          qwen2           |     -     |    72b     | 41GB  | `ollama run qwen2:72b`                    |
|          qwen2           |     -     |     7b     | 4.4GB | `ollama run qwen2:7b`                     |
|          qwen2           |     -     |    1.5b    | 935MB | `ollama run qwen2:1.5b`                   |
|          qwen2           |     -     |    0.5b    | 352MB | `ollama run qwen2:0.5b`                   |
|    deepseek-coder-v2     |   Code    |    236b    | 133GB | `ollama run deepseek-coder-v2:236b`       |
|    deepseek-coder-v2     |   Code    |    16b     | 8.9GB | `ollama run deepseek-coder-v2:16b`        |
|           phi3           |     -     |    14b     | 7.9GB | `ollama run phi3:14b`                     |
|           phi3           |     -     |    3.8b    | 2.2GB | `ollama run phi3:3.8b`                    |
|         mistral          |     -     |     7b     | 4.1GB | `ollama run mistral:7b`                   |
|         mixtral          |     -     |   8x22b    | 80GB  | `ollama run mixtral:8x22b`                |
|         mixtral          |     -     |    8x7b    | 26GB  | `ollama run mixtral:8x7b`                 |
|        codegemma         |   Code    |     7b     | 5.0GB | `ollama run codegemma:7b`                 |
|        codegemma         |   Code    |     2b     | 1.6GB | `ollama run codegemma:2b`                 |
|        command-r         |     -     |    35b     | 20GB  | `ollama run command-r:35b`                |
|      command-r-plus      |     -     |    104b    | 59GB  | `ollama run command-r-plus:104b`          |
|          llava           |  Vision   |    34b     | 20GB  | `ollama run llava:34b`                    |
|          llava           |  Vision   |    13b     | 8.0GB | `ollama run llava:13b`                    |
|          llava           |  Vision   |     7b     | 4.7GB | `ollama run llava:7b`                     |
|          llama3          |     -     |    70b     | 40GB  | `ollama run llama3:70b`                   |
|          llama3          |     -     |     8b     | 4.7GB | `ollama run llama3:8b`                    |
|          gemma           |     -     |     7b     | 5.0GB | `ollama run gemma:7b`                     |
|          gemma           |     -     |     2b     | 1.7GB | `ollama run gemma:2b`                     |
|           qwen           |     -     |    110b    | 63GB  | `ollama run qwen:110b`                    |
|           qwen           |     -     |    72b     | 41GB  | `ollama run qwen:72b`                     |
|           qwen           |     -     |    32b     | 18GB  | `ollama run qwen:32b`                     |
|           qwen           |     -     |    14b     | 8.2GB | `ollama run qwen:14b`                     |
|           qwen           |     -     |     7b     | 4.5GB | `ollama run qwen:7b`                      |
|           qwen           |     -     |     4b     | 2.3GB | `ollama run qwen:4b`                      |
|           qwen           |     -     |    1.8b    | 1.1GB | `ollama run qwen:1.8b`                    |
|           qwen           |     -     |    0.5b    | 395MB | `ollama run qwen:0.5b`                    |
|          llama2          |     -     |    70b     | 39GB  | `ollama run llama2:70b`                   |
|          llama2          |     -     |    13b     | 7.4GB | `ollama run llama2:13b`                   |
|          llama2          |     -     |     7b     | 3.8GB | `ollama run llama2:7b`                    |
|        codellama         |   Code    |    70b     | 39GB  | `ollama run codellama:70b`                |
|        codellama         |   Code    |    34b     | 19GB  | `ollama run codellama:34b`                |
|        codellama         |   Code    |    13b     | 7.4GB | `ollama run codellama:13b`                |
|        codellama         |   Code    |     7b     | 3.8GB | `ollama run codellama:7b`                 |
|     dolphin-mixtral      |     -     |    8x7b    | 26GB  | `ollama run dolphin-mixtral:8x7b`         |
|     dolphin-mixtral      |     -     |   8x22b    | 80GB  | `ollama run dolphin-mixtral:8x22b`        |
|     nomic-embed-text     | Embedding |    v1.5    | 274MB | `ollama pull nomic-embed-text:v1.5`       |
|    llama2-uncensored     |     -     |    70b     | 39GB  | `ollama run llama2-uncensored:70b`        |
|    llama2-uncensored     |     -     |     7b     | 3.8GB | `ollama run llama2-uncensored:7b`         |
|           phi            |     -     |    2.7b    | 1.6GB | `ollama run phi:2.7b`                     |
|      deepseek-coder      |   Code    |    33b     | 19GB  | `ollama run deepseek-coder:33b`           |
|      deepseek-coder      |   Code    |    6.7b    | 3.8GB | `ollama run deepseek-coder:6.7b`          |
|      deepseek-coder      |   Code    |    1.3b    | 776MB | `ollama run deepseek-coder:1.3b`          |
|     dolphin-mistral      |     -     |     7b     | 4.1GB | `ollama run dolphin-mistral:7b`           |
|        orca-mini         |     -     |    70b     | 39GB  | `ollama run orca-mini:70b`                |
|        orca-mini         |     -     |    13b     | 7.4GB | `ollama run orca-mini:13b`                |
|        orca-mini         |     -     |     7b     | 3.8GB | `ollama run orca-mini:7b`                 |
|        orca-mini         |     -     |     3b     | 2.0GB | `ollama run orca-mini:3b`                 |
|    mxbai-embed-large     | Embedding |    335m    | 670MB | `ollama pull mxbai-embed-large:335m`      |
|      dolphin-llama3      |     -     |    70b     | 40GB  | `ollama run dolphin-llama3:70b`           |
|      dolphin-llama3      |     -     |     8b     | 4.7GB | `ollama run dolphin-llama3:8b`            |
|          zephyr          |     -     |    141b    | 80GB  | `ollama run zephyr:141b`                  |
|          zephyr          |     -     |     7b     | 4.1GB | `ollama run zephyr:7b`                    |
|        starcoder2        |   Code    |    15b     | 9.1GB | `ollama run starcoder2:15b`               |
|        starcoder2        |   Code    |     7b     | 4.0GB | `ollama run starcoder2:7b`                |
|        starcoder2        |   Code    |     3b     | 1.7GB | `ollama run starcoder2:3b`                |
|     mistral-openorca     |     -     |     7b     | 4.1GB | `ollama run mistral-openorca:7b`          |
|            yi            |     -     |    34b     | 19GB  | `ollama run yi:34b`                       |
|            yi            |     -     |     9b     | 5.0GB | `ollama run yi:9b`                        |
|            yi            |     -     |     6b     | 3.5GB | `ollama run yi:6b`                        |
|      llama2-chinese      |     -     |    13b     | 7.4GB | `ollama run llama2-chinese:13b`           |
|      llama2-chinese      |     -     |     7b     | 3.8GB | `ollama run llama2-chinese:7b`            |
|       llava-llama3       |  Vision   |     8b     | 5.5GB | `ollama run llava-llama3:8b`              |
|          vicuna          |     -     |    33b     | 18GB  | `ollama run vicuna:33b`                   |
|          vicuna          |     -     |    13b     | 7.4GB | `ollama run vicuna:13b`                   |
|          vicuna          |     -     |     7b     | 3.8GB | `ollama run vicuna:7b`                    |
|       nous-hermes2       |     -     |    34b     | 19GB  | `ollama run nous-hermes2:34b`             |
|       nous-hermes2       |     -     |   10.7b    | 6.1GB | `ollama run nous-hermes2:10.7b`           |
|        tinyllama         |     -     |    1.1b    | 638MB | `ollama run tinyllama:1.1b`               |
| wizard-vicuna-uncensored |     -     |    30b     | 18GB  | `ollama run wizard-vicuna-uncensored:30b` |
| wizard-vicuna-uncensored |     -     |    13b     | 7.4GB | `ollama run wizard-vicuna-uncensored:13b` |
| wizard-vicuna-uncensored |     -     |     7b     | 3.8GB | `ollama run wizard-vicuna-uncensored:7b`  |
|        codestral         |   Code    |    22b     | 13GB  | `ollama run codestral:22b`                |
|        starcoder         |   Code    |    15b     | 9.0GB | `ollama run starcoder:15b`                |
|        starcoder         |   Code    |     7b     | 4.3GB | `ollama run starcoder:7b`                 |
|        starcoder         |   Code    |     3b     | 1.8GB | `ollama run starcoder:3b`                 |
|        starcoder         |   Code    |     1b     | 726MB | `ollama run starcoder:1b`                 |
|        wizardlm2         |     -     |   8x22b    | 80GB  | `ollama run wizardlm2:8x22b`              |
|        wizardlm2         |     -     |     7b     | 4.1GB | `ollama run wizardlm2:7b`                 |
|         openchat         |     -     |     7b     | 4.1GB | `ollama run openchat:7b`                  |
|           aya            |     -     |    35b     | 20GB  | `ollama run aya:35b`                      |
|           aya            |     -     |     8b     | 4.8GB | `ollama run aya:8b`                       |
|       tinydolphin        |     -     |    1.1b    | 637MB | `ollama run tinydolphin:1.1b`             |
|       stable-code        |   Code    |     3b     | 1.6GB | `ollama run stable-code:3b`               |
|        openhermes        |     -     |    v2.5    | 4.1GB | `ollama run openhermes:v2.5`              |
|       wizardcoder        |   Code    |    33b     | 19GB  | `ollama run wizardcoder:33b`              |
|       wizardcoder        |   Code    |   python   | 3.8GB | `ollama run wizardcoder:python`           |
|         codeqwen         |   Code    |     7b     | 4.2GB | `ollama run codeqwen:7b`                  |
|       wizard-math        |     -     |    70b     | 39GB  | `ollama run wizard-math:70b`              |
|       wizard-math        |     -     |    13b     | 7.4GB | `ollama run wizard-math:13b`              |
|       wizard-math        |     -     |     7b     | 4.1GB | `ollama run wizard-math:7b`               |
|       granite-code       |   Code    |    34b     | 19GB  | `ollama run granite-code:34b`             |
|       granite-code       |   Code    |    20b     | 12GB  | `ollama run granite-code:20b`             |
|       granite-code       |   Code    |     8b     | 4.6GB | `ollama run granite-code:8b`              |
|       granite-code       |   Code    |     3b     | 2.0GB | `ollama run granite-code:3b`              |
|        stablelm2         |     -     |    12b     | 7.0GB | `ollama run stablelm2:12b`                |
|        stablelm2         |     -     |    1.6b    | 983MB | `ollama run stablelm2:1.6b`               |
|       neural-chat        |     -     |     7b     | 4.1GB | `ollama run neural-chat:7b`               |
|        all-minilm        | Embedding |    33m     | 67MB  | `ollama pull all-minilm:33m`              |
|        all-minilm        | Embedding |    22m     | 46MB  | `ollama pull all-minilm:22m`              |
|     phind-codellama      |   Code    |    34b     | 19GB  | `ollama run phind-codellama:34b`          |
|       dolphincoder       |   Code    |    15b     | 9.1GB | `ollama run dolphincoder:15b`             |
|       dolphincoder       |   Code    |     7b     | 4.2GB | `ollama run dolphincoder:7b`              |
|       nous-hermes        |     -     |    13b     | 7.4GB | `ollama run nous-hermes:13b`              |
|       nous-hermes        |     -     |     7b     | 3.8GB | `ollama run nous-hermes:7b`               |
|         sqlcoder         |   Code    |    15b     | 9.0GB | `ollama run sqlcoder:15b`                 |
|         sqlcoder         |   Code    |     7b     | 4.1GB | `ollama run sqlcoder:7b`                  |
|     llama3-gradient      |     -     |    70b     | 40GB  | `ollama run llama3-gradient:70b`          |
|     llama3-gradient      |     -     |     8b     | 4.7GB | `ollama run llama3-gradient:8b`           |
|       starling-lm        |     -     |     7b     | 4.1GB | `ollama run starling-lm:7b`               |
|          xwinlm          |     -     |    13b     | 7.4GB | `ollama run xwinlm:13b`                   |
|          xwinlm          |     -     |     7b     | 3.8GB | `ollama run xwinlm:7b`                    |
|       yarn-llama2        |     -     |    13b     | 7.4GB | `ollama run yarn-llama2:13b`              |
|       yarn-llama2        |     -     |     7b     | 3.8GB | `ollama run yarn-llama2:7b`               |
|       deepseek-llm       |     -     |    67b     | 38GB  | `ollama run deepseek-llm:67b`             |
|       deepseek-llm       |     -     |     7b     | 4.0GB | `ollama run deepseek-llm:7b`              |
|      llama3-chatqa       |     -     |    70b     | 40GB  | `ollama run llama3-chatqa:70b`            |
|      llama3-chatqa       |     -     |     8b     | 4.7GB | `ollama run llama3-chatqa:8b`             |
|          orca2           |     -     |    13b     | 7.4GB | `ollama run orca2:13b`                    |
|          orca2           |     -     |     7b     | 3.8GB | `ollama run orca2:7b`                     |
|          solar           |     -     |   10.7b    | 6.1GB | `ollama run solar:10.7b`                  |
|     samantha-mistral     |     -     |     7b     | 4.1GB | `ollama run samantha-mistral:7b`          |
|       dolphin-phi        |     -     |    2.7b    | 1.6GB | `ollama run dolphin-phi:2.7b`             |
|      stable-beluga       |     -     |    70b     | 39GB  | `ollama run stable-beluga:70b`            |
|      stable-beluga       |     -     |    13b     | 7.4GB | `ollama run stable-beluga:13b`            |
|      stable-beluga       |     -     |     7b     | 3.8GB | `ollama run stable-beluga:7b`             |
|        moondream         |  Vision   |    1.8b    | 1.7GB | `ollama run moondream:1.8b`               |
|  snowflake-arctic-embed  | Embedding |    335m    | 669MB | `ollama pull snowflake-arctic-embed:335m` |
|  snowflake-arctic-embed  | Embedding |    137m    | 274MB | `ollama pull snowflake-arctic-embed:137m` |
|  snowflake-arctic-embed  | Embedding |    110m    | 219MB | `ollama pull snowflake-arctic-embed:110m` |
|  snowflake-arctic-embed  | Embedding |    33m     | 67MB  | `ollama pull snowflake-arctic-embed:33m`  |
|  snowflake-arctic-embed  | Embedding |    22m     | 46MB  | `ollama pull snowflake-arctic-embed:22m`  |
|         bakllava         |  Vision   |     7b     | 4.7GB | `ollama run bakllava:7b`                  |
|   wizardlm-uncensored    |     -     |    13b     | 7.4GB | `ollama run wizardlm-uncensored:13b`      |
|       deepseek-v2        |     -     |    236b    | 133GB | `ollama run deepseek-v2:236b`             |
|       deepseek-v2        |     -     |    16b     | 8.9GB | `ollama run deepseek-v2:16b`              |
|        medllama2         |     -     |     7b     | 3.8GB | `ollama run medllama2:7b`                 |
|       yarn-mistral       |     -     |     7b     | 4.1GB | `ollama run yarn-mistral:7b`              |
|        llama-pro         |     -     |  instruct  | 4.7GB | `ollama run llama-pro:instruct`           |
|   nous-hermes2-mixtral   |     -     |    8x7b    | 26GB  | `ollama run nous-hermes2-mixtral:8x7b`    |
|         meditron         |     -     |    70b     | 39GB  | `ollama run meditron:70b`                 |
|         meditron         |     -     |     7b     | 3.8GB | `ollama run meditron:7b`                  |
|        nexusraven        |     -     |    13b     | 7.4GB | `ollama run nexusraven:13b`               |
|          codeup          |   Code    |    13b     | 7.4GB | `ollama run codeup:13b`                   |
|        llava-phi3        |  Vision   |    3.8b    | 2.9GB | `ollama run llava-phi3:3.8b`              |
|       everythinglm       |     -     |    13b     | 7.4GB | `ollama run everythinglm:13b`             |
|           glm4           |     -     |     9b     | 5.5GB | `ollama run glm4:9b`                      |
|        codegeex4         |   Code    |     9b     | 5.5GB | `ollama run codegeex4:9b`                 |
|        magicoder         |   Code    |     7b     | 3.8GB | `ollama run magicoder:7b`                 |
|     stablelm-zephyr      |     -     |     3b     | 1.6GB | `ollama run stablelm-zephyr:3b`           |
|        codebooga         |   Code    |    34b     | 19GB  | `ollama run codebooga:34b`                |
|       mistrallite        |     -     |     7b     | 4.1GB | `ollama run mistrallite:7b`               |
|      wizard-vicuna       |     -     |    13b     | 7.4GB | `ollama run wizard-vicuna:13b`            |
|       duckdb-nsql        |   Code    |     7b     | 3.8GB | `ollama run duckdb-nsql:7b`               |
|       megadolphin        |     -     |    120b    | 68GB  | `ollama run megadolphin:120b`             |
|         goliath          |     -     | 120b-q4_0  | 66GB  | `ollama run goliath:120b-q4_0`            |
|          notux           |     -     |    8x7b    | 26GB  | `ollama run notux:8x7b`                   |
|         falcon2          |     -     |    11b     | 6.4GB | `ollama run falcon2:11b`                  |
|   open-orca-platypus2    |     -     |    13b     | 7.4GB | `ollama run open-orca-platypus2:13b`      |
|          notus           |     -     |     7b     | 4.1GB | `ollama run notus:7b`                     |
|           dbrx           |     -     |    132b    | 74GB  | `ollama run dbrx:132b`                    |
|        internlm2         |     -     |     7b     | 4.5GB | `ollama run internlm2:7b`                 |
|          alfred          |     -     |    40b     | 24GB  | `ollama run alfred:40b`                   |
|   llama3-groq-tool-use   |     -     |    70b     | 40GB  | `ollama run llama3-groq-tool-use:70b`     |
|   llama3-groq-tool-use   |     -     |     8b     | 4.7GB | `ollama run llama3-groq-tool-use:8b`      |
|        mathstral         |     -     |     7b     | 4.1GB | `ollama run mathstral:7b`                 |
|     firefunction-v2      |     -     |    70b     | 40GB  | `ollama run firefunction-v2:70b`          |
|        nuextract         |     -     |    3.8b    | 2.2GB | `ollama run nuextract:3.8b`               |

</details>

最新支持模型请参考：[https://ollama.com/search](https://ollama.com/search)

> 注意：运行 7B 模型至少需要 8GB 内存，运行 13B 模型至少需要 16GB 内存，运行 33B 模型至少需要 32GB 内存。

## 四、Ollama 常用命令

终端输入 `Ollama`，输出如下：

```bash
Usage:
  ollama [flags]
  ollama [command]

Available Commands:
  serve       Start ollama
  create      Create a model from a Modelfile
  show        Show information for a model
  run         Run a model
  stop        Stop a running model
  pull        Pull a model from a registry
  push        Push a model to a registry
  list        List models
  ps          List running models
  cp          Copy a model
  rm          Remove a model
  help        Help about any command

Flags:
  -h, --help      help for ollama
  -v, --version   Show version information

Use "ollama [command] --help" for more information about a command.
```

总结如下：

| 命令              | 描述               |
|-----------------|:-----------------|
| `ollama serve`  | 启动 Ollama        |
| `ollama create` | 从 Modelfile 创建模型 |
| `ollama show`   | 显示模型信息           |
| `ollama run`    | 运行模型             |
| `ollama stop`   | 停止正在运行的模型        |
| `ollama pull`   | 从注册表中拉取模型        |
| `ollama push`   | 将模型推送到注册表        |
| `ollama list`   | 列出所有模型           |
| `ollama ps`     | 列出正在运行的模型        |
| `ollama cp`     | 复制模型             |
| `ollama rm`     | 删除模型             |
| `ollama help`   | 显示任意命令的帮助信息      |

| 标志              | 描述               |
|-----------------|------------------|
| `-h, --help`    | 显示 Ollama 的帮助信息  |
| `-v, --version` | 显示版本信息           |

多行输入命令时，可以使用 `"""` 进行换行。

![](../images/C1-1-1.png)

使用 `"""` 结束换行。

![](../images/C1-1-2.png)

终止 Ollama 模型推理服务，可以使用 `/bye`。

![](../images/C1-1-3.png)

注意：Ollama 进程会一直运行，如果需要终止 Ollama 所有相关进程，可以使用以下命令：

```bash
Get-Process | Where-Object {$_.ProcessName -like '*ollama*'} | Stop-Process
```

---

## 3. 03_handy-ollama_C2_1._20Ollama_20_20macOS_20_

原始文件：handy_ollama/03_handy-ollama_C2_1._20Ollama_20_20macOS_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C2/1.%20Ollama%20在%20macOS%20下的安装与配置.md -->
<!-- 导入时间：2026-06-11 14:46:44 -->

# Ollama 安装与配置 - macOS 系统篇

## 简介

本节学习如何在 macOS 系统中完成 Ollama 的安装与配置，主要分为以下三部分:

* 访问官网直接完成下载
* 运行 Ollama
* 安装 Enchanted

## 一、访问官网直接完成下载

1. 访问官网主页

   > Ollama 下载：https://ollama.com/download
   > 
   > Ollama 官方主页：https://ollama.com
   > 
   > Ollama 官方 GitHub 源代码仓库：[https://github.com/ollama/ollama/](https://github.com/ollama/ollama)

   ![](../images/C2-1-1.png)

2. 等待浏览器下载文件 Ollama-darwin.zip，完成后双击该文件解压，双击解压后文件并将出现如下弹窗。

   ![](../images/C2-1-2.png)

   点击`打开`后会出现如下弹窗，我们点击`Move to Applications`即可。

   ![](../images/C2-1-3.png)
3. 安装完成后，可以右上角状态栏看到 Ollama 图标，点击 `Quit Ollama` 可以退出 Ollama 。

   ![](../images/C2-1-4.jpg)

## 二、运行 Ollama

- 终端命令启动

```bash
ollama run qwen2:0.5b
```
> 第一次启动需要下载对应模型文件，因此我们选择下载千问2的0.5b版本节省时间。可以点击官网右上角的 [Models](https://ollama.com/library) 获取Ollama支持的模型。

> 加载完成后可以在终端与模型进行对话，`/bye`结束对话。

![](../images/C2-1-5.png)

## 三、安装 Enchanted
Enchanted 是一款开源、兼容 Ollama 的优雅 macOS/iOS/visionOS 应用程序，是一款可以连接私人模型的 ChatGPT 应用程序 UI。可以在 [Enchanted](https://github.com/AugustDev/enchanted) 点击 App Store 进行下载。

![](../images/C2-1-6.png)

我们在运行 Ollama 之后，直接打开 Enchanted 就可以连接到 Ollama。

![](../images/C2-1-7.png)

---

## 4. 04_handy-ollama_C2_2._20Ollama_20_20Windows_20_

原始文件：handy_ollama/04_handy-ollama_C2_2._20Ollama_20_20Windows_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C2/2.%20Ollama%20在%20Windows%20下的安装与配置.md -->
<!-- 导入时间：2026-06-11 14:46:45 -->

# Ollama 安装与配置 - Windows 系统篇

## 简介

本节学习如何在 Windows 系统中完成 Ollama 的安装与配置，主要分为以下几个部分:

* 访问官网直接完成下载
* 环境变量配置
* 运行 Ollama
* 验证安装成功🎉

## 一、访问官网直接完成下载

1. 访问官网主页

   > Ollama 下载：https://ollama.com/download
   > 
   > Ollama 官方主页：https://ollama.com
   > 
   > Ollama 官方 GitHub 源代码仓库：[https://github.com/ollama/ollama/](https://github.com/ollama/ollama)

   ![1](../images/C2-2-1.png)
2. 等待浏览器下载文件 OllamaSetup.exe，完成后双击该文件，出现如下弹窗，点击 `Install` 等待下载完成即可。

   ![img](../images/C2-2-2.png)
3. 安装完成后，可以看到 Ollama 已经默认运行了。可以通过底部的导航栏找到 Ollama 标志，并右键后点击 `Quit Ollama` 退出Ollama或者查看 `logs`。

   ![](../images/C2-2-3.png)

## 二、环境变量配置

> **Ollama**可以像其他软件一样在电脑上完成一键安装，不同的是，建议按照实际需求配置下系统环境变量参数。以下是 Ollama 的环境变量配置说明。

| 参数                       | 标识与配置                                                                                                                              |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| OLLAMA_MODELS            | 表示模型文件的存放目录，默认目录为**当前用户目录**即  `C:\Users%username%.ollama\models`<br />Windows 系统 **建议不要放在C盘**，可放在其他盘（如 `E:\ollama\models`）         |
| OLLAMA_HOST              | 表示ollama 服务监听的网络地址，默认为**127.0.0.1** <br />如果想要允许其他电脑访问 Ollama（如局域网中的其他电脑），**建议设置**成 **0.0.0.0**                                    |
| OLLAMA_PORT              | 表示ollama 服务监听的默认端口，默认为**11434** <br />如果端口有冲突，可以修改设置成其他端口（如**8080**等）                                                              |
| OLLAMA_ORIGINS           | 表示HTTP 客户端的请求来源，使用半角逗号分隔列表<br />如果本地使用不受限制，可以设置成星号 `*`                                                                             |
| OLLAMA_KEEP_ALIVE        | 表示大模型加载到内存中后的存活时间，默认为**5m**即 5 分钟<br />（如纯数字300 代表 300 秒，0 代表处理请求响应后立即卸载模型，任何负数则表示一直存活）<br />建议设置成 **24h** ，即模型在内存中保持 24 小时，提高访问速度 |
| OLLAMA_NUM_PARALLEL      | 表示请求处理的并发数量，默认为**1** （即单并发串行处理请求）<br />建议按照实际需求进行调整                                                                                |
| OLLAMA_MAX_QUEUE         | 表示请求队列长度，默认值为**512** <br />建议按照实际需求进行调整，超过队列长度的请求会被抛弃                                                                              |
| OLLAMA_DEBUG             | 表示输出 Debug 日志，应用研发阶段可以设置成**1** （即输出详细日志信息，便于排查问题）                                                                                  |
| OLLAMA_MAX_LOADED_MODELS | 表示最多同时加载到内存中模型的数量，默认为**1** （即只能有 1 个模型在内存中）                                                                                        |

**对于初学者，我们强烈建议你配置 `OLLAMA_MODELS` 来更改模型存储位置。** 默认情况下，Ollama 模型会存储在 C 盘用户目录下的 `.ollama/models` 文件夹，占用 C 盘空间。  将其更改到其他分区可以更好地管理你的存储。

**步骤 1：找到系统环境变量的设置入口。**

方法 1：开始->设置->关于->高级系统设置->系统属性->环境变量。

方法 2：此电脑->右键->属性->高级系统设置->环境变量。

方法 3：开始->控制面板->系统和安全->系统->高级系统设置->系统属性->环境变量。

方法 4：Win+R 打开运行窗口，输入 `sysdm.cpl`，回车打开系统属性，选择高级选项卡，点击环境变量。

**步骤 2：设置 `OLLAMA_MODELS` 环境变量 (更改模型存储位置)**

1. 在 “**环境变量**” 窗口的 “**系统变量(S)**” 区域 (或者 “用户变量(U)” 区域，根据你的需求选择)，点击 “**新建(W)...**” 按钮。
2. 在 “**变量名(N)**” 输入框中，输入： `OLLAMA_MODELS`  (注意大小写，建议全部大写)。
3. 在 “**变量值(V)**” 输入框中，输入你想要设置的模型存储路径。  **例如，如果你想将模型存储到 E 盘的 `ollama\models` 文件夹下，你可以在 “变量值(V)” 中输入： `E:\ollama\models`**  (请根据你的实际情况修改盘符和文件夹路径)。
    * **注意：**  请确保你输入的路径是 **已经存在的文件夹** 或者 **你希望创建的文件夹的父目录存在**。  Ollama 在首次运行时可能会自动创建 `models` 文件夹，但最好提前创建好 `ollama` 文件夹，确保路径的正确性。
    * **示例：**  为了将模型存储到 E 盘的 `ollama\models` 文件夹，你可以在 “变量值(V)” 中输入：  `E:\ollama\models`
4. 点击 “**确定**” 按钮，关闭 “**新建系统变量**” (或者 “新建用户变量”) 窗口。

> **注意：** 如果你不知道如何设置 `OLLAMA_MODELS` 环境变量，可以参考下面的示例。

![](../images/C2-2-7.png)

**(可选) 设置 `OLLAMA_HOST` 环境变量 (修改监听地址)。**

如果你需要让局域网内的其他设备也能访问你的 Ollama 服务，可以配置 `OLLAMA_HOST` 环境变量。

1. 同样在 “**环境变量**” 窗口的 “**系统变量(S)**” 区域 (或者 “用户变量(U)” 区域)，点击 “**新建(W)...**” 按钮。
2. 在 “**变量名(N)**” 输入框中，输入： `OLLAMA_HOST`
3. 在 “**变量值(V)**” 输入框中，输入 `0.0.0.0:11434`  (或者你想要指定的端口号，默认端口是 11434)。
    * `0.0.0.0` 表示监听所有网络接口，允许局域网访问。
    * `11434` 是 Ollama 默认端口。
    * **示例：**  `0.0.0.0:11434`
4. 点击 “**确定**” 按钮，关闭 “**新建系统变量**” (或者 “新建用户变量”) 窗口。

**步骤 3：重启 Ollama 或 PowerShell 使环境变量生效**

环境变量设置完成后，你需要 **重启 Ollama 服务** 或者 **重新启动你的 命令提示符 (CMD) 或 PowerShell 窗口**，才能让新的环境变量生效。

* **重启 Ollama 服务:** 如果你运行了 `ollama serve`，先 `Ctrl + C` 停止，再重新运行 `ollama serve`。
* **重启命令提示符/PowerShell:** 关闭所有已打开的窗口，重新打开新的窗口。

**步骤 4：验证环境变量是否生效**

1. 重新打开 **命令提示符 (CMD)** 或者 **PowerShell**。

2. **验证 `OLLAMA_MODELS`:** 输入以下命令并回车：
```bash
echo %OLLAMA_MODELS%
```

> 输出：`E:\ollama\models`  (如果你设置的是 `E:\ollama\models`)

![](../images/C2-2-8.png)

## 三、运行Ollama

- 命令行语句启动

```bash
ollama serve
```

> 启动 Ollama 时会报错如下，因为 Windows 系统安装 Ollama 时会**默认开机启动**，**Ollama** 服务默认是 http://127.0.0.1:11434
>
> `Error: listen tcp 127.0.0.1:11434: bind: Only one usage of each socket address (protocol/network address/port) is normally permitted.`

- 解决方法：

1. 快捷键 `Win+X` 打开任务管理器，点击 `启动`，禁用 Ollama，并在**进程**中结束 Ollama 的任务。

   ![](../images/C2-2-4.png)
2. 再次使用 `ollama serve`打开 Ollama。

- 验证成功启动：

1. 快捷键 `Win+R`，输入 `cmd`，打开命令行终端。
2. 输入 `netstat -aon|findstr 11434` 查看占用端口11434的进程。

```bash
netstat -aon|findstr 11434
```

> 输出：` TCP 127.0.0.1:11434 0.0.0.0:0 LISTENING 17556`
>
> 显示11434端口被17556进程占用

3. 查看该进程运行的情况，发现 Ollama 已经启动。

```bash
tasklist|findstr "17556"
```

> 输出如下：`ollama.exe 17556 Console 1 31,856 K`

## 四、验证安装成功🎉

- 终端输入：

```bash
ollama -h
```

输出如下：即表示安装成功🎉

```bash

Large language model runner

Usage:
  ollama [flags]
  ollama [command]

Available Commands:
  serve       Start ollama
  create      Create a model from a Modelfile
  show        Show information for a model
  run         Run a model
  pull        Pull a model from a registry
  push        Push a model to a registry
  list        List models
  ps          List running models
  cp          Copy a model
  rm          Remove a model
  help        Help about any command

Flags:
  -h, --help      help for ollama
  -v, --version   Show version information
```

- 终端使用Ollama :


> [library (ollama.com)](https://ollama.com/library) 这里是ollama的模型库，搜索你想要的模型，然后直接启动！

```bash
ollama run llama3
```

> 下载速度取决于你的带宽，下载完毕即可使用✌记得使用 `control + D` 退出聊天

![XIA](../images/C2-2-5.png)


## 五、如何取消开机自启

（截至2024-08-19）目前 Ollama 在 Windows 系统下默认开机自启，如果不需要开机自启，可以通过以下步骤取消。

打开任务管理器，点击 `启动应用`，找到 `ollama.exe` ，右键点击 `禁用` 即可。

![](../images/C2-2-6.png)




## 参考链接

- [Ollama完整教程：本地LLM管理、WebUI对话、Python/Java客户端API应用](https://www.cnblogs.com/obullxl/p/18295202/NTopic2024071001)

---

## 5. 05_handy-ollama_C2_3._20Ollama_20_20Linux_20_

原始文件：handy_ollama/05_handy-ollama_C2_3._20Ollama_20_20Linux_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C2/3.%20Ollama%20在%20Linux%20下的安装与配置.md -->
<!-- 导入时间：2026-06-11 14:46:45 -->

# Ollama 安装与配置 - Linux 系统篇

## 简介

本节学习如何在 Linux 系统中完成 Ollama 的安装与配置，以及对 Ollama 更新，特定版本的安装，查看日志和卸载。

## 一、快速安装

> Ollama 下载：https://ollama.com/download
> 
> Ollama 官方主页：https://ollama.com
> 
> Ollama 官方 GitHub 源代码仓库：[https://github.com/ollama/ollama/](https://github.com/ollama/ollama)
> 
> 官网提供了一条命令行快速安装的方法。

![](../images/C2-3-1.png)

```shell
curl -fsSL https://ollama.com/install.sh | sh
```

![](../images/C2-3-2.png)

此命令将自动下载最新版本的 Ollama 并完成安装，以下是 Ollama 使用常见的指令：

```bash

ollama serve         #启动ollama
ollama create        #从模型文件创建模型
ollama show          #显示模型信息
ollama run           #运行模型
ollama pull          #从注册表中拉取模型
ollama push          #将模型推送到注册表
ollama list          #列出模型
ollama cp            #复制模型
ollama rm            #删除模型
ollama help          #获取有关任何命令的帮助信息
```

- 验证安装完成，在 `Exec` 处输入：

```bash
ollama -h
```

输出如下：即表示安装成功🎉

![](../images/C2-3-3.png)

- 开启并使用 Ollama

首先，在终端中开启 Ollama，并在后台挂起

```shell
ollama serve
```

![](../images/C2-3-4.png)

>  [library (ollama.com)](https://ollama.com/library)这里是 Ollama 的模型库，搜索你想要的模型，开启新的终端，启动！

```bash
ollama run llama3
```

> 下载速度取决于你的带宽，下载完毕即可使用✌记得使用 `control + D` 退出聊天

![](../images/C2-3-5.png)

## 二、手动安装
> 注意： 如果之前已经安装了旧版本的ollama，那么需要先完成手动卸载，`sudo rm -rf /usr/lib/ollama`
> 更多需求👉参考[官网](https://github.com/ollama/ollama/blob/main/docs/linux.md)

### 2.1 下载并解压与操作系统匹配的安装包

```shell
curl -L https://ollama.com/download/ollama-linux-amd64.tgz -o ollama-linux-amd64.tgz
sudo tar -C /usr -xzf ollama-linux-amd64.tgz
```

**AMD GPU**下载：

```shell
curl -L https://ollama.com/download/ollama-linux-amd64-rocm.tgz -o ollama-linux-amd64-rocm.tgz
sudo tar -C /usr -xzf ollama-linux-amd64-rocm.tgz
```

**ARM 64**下载：

```shell
curl -L https://ollama.com/download/ollama-linux-arm64.tgz -o ollama-linux-arm64.tgz
sudo tar -C /usr -xzf ollama-linux-arm64.tgz
```

### 2.2 启动 Ollama并验证

输入以下命令启动 Ollama：

```shell
ollama serve
```

另开启一个终端，输入以下命令，验证ollama是否运行成功
```shell
ollama -v
```

### 2.3 将 Ollama 添加为自启动服务（推荐）

首先，为 Ollama 创建用户和组：

```shell
sudo useradd -r -s /bin/false -U -m -d /usr/share/ollama ollama
sudo usermod -a -G ollama $(whoami)
```

然后在该位置：`/etc/systemd/system/ollama.service` 创建服务文件

```ini
[Unit]
Description=Ollama Service
After=network-online.target

[Service]
ExecStart=/usr/bin/ollama serve
User=ollama
Group=ollama
Restart=always
RestartSec=3
Environment="PATH=$PATH"

[Install]
WantedBy=default.target
```

最后启动服务：

```shell
sudo systemctl daemon-reload
sudo systemctl enable ollama
```


## 三、更新

再次运行之前的安装语句来更新 Ollama：

```shell
curl -fsSL https://ollama.com/install.sh | sh
```

或者重新下载最新的Ollama包：

```shell
curl -L https://ollama.com/download/ollama-linux-amd64.tgz -o ollama-linux-amd64.tgz
sudo tar -C /usr -xzf ollama-linux-amd64.tgz
```

## 四、安装特定版本

设置 `OLLAMA_VERSION`字段，，可以安装对应的版本

```
curl -fsSL https://ollama.com/install.sh | OLLAMA_VERSION=0.5.7 sh
```

## 五、查看日志

查看作为启动服务运行的 Ollama 的日志：

```shell
journalctl -e -u ollama
```

## 六、卸载

- 删除 Ollama 服务：

```shell
sudo systemctl stop ollama
sudo systemctl disable ollama
sudo rm /etc/systemd/system/ollama.service
```

- 从 bin 目录中删除 Ollama 二进制文件： `/usr/local/bin `,`/usr/bin` ,`/bin`

```shell
sudo rm $(which ollama)
```

- 删除下载的模型和 Ollama 服务用户和组：

```shell
sudo rm -r /usr/share/ollama
sudo userdel ollama
sudo groupdel ollama
```

- 删除下载的库文件
```shell
sudo rm -rf /usr/local/lib/ollama
```

---

## 6. 06_handy-ollama_C2_4._20Ollama_20_20Docker_20_

原始文件：handy_ollama/06_handy-ollama_C2_4._20Ollama_20_20Docker_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C2/4.%20Ollama%20在%20Docker%20下的安装与配置.md -->
<!-- 导入时间：2026-06-11 14:46:46 -->

# Ollama 安装与配置 - docker 篇

## 简介

本节学习如何在 Docker 中完成 Ollama 的安装与配置。

> Docker是一种虚拟化的容器技术，其基于镜像，可以秒级启动各种容器。其中的每一种容器都是一个完整的运行环境，可以实现容器之间的隔离。
>
> Ollama 下载：https://ollama.com/download
> 
> Ollama 官方主页：https://ollama.com
> 
> Ollama 官方 GitHub 源代码仓库：[https://github.com/ollama/ollama/](https://github.com/ollama/ollama)
> 
> docker安装官方教程：https://hub.docker.com/r/ollama/ollama

![](../images/C2-4-1.png)

## 一、拉取 Ollama 镜像

> 笔者事先在Windows系统下载了docker👉[docker安装下载官方网站](https://docs.docker.com/desktop/install/windows-install/)

**方式一：Docker 软件在可视化界面中搜索并下载**

![](../images/C2-4-2.png)

**方式二：官网推荐直接使用下面的指令拉取下载镜像，本项目只需在CPU上即可运行。**

```bash
# CPU 或者 Nvidia GPU 
docker pull ollama/ollama

# AMD GPU
docker pull ollama/ollama:rocm
```

注：如果读者想要使用具体的版本的镜像，明确运行环境，可以使用下面的指令:

```bash
# CPU 或 Nvidia GPU下载ollama 0.3.0
docker pull ollama/ollama:0.3.0
# AMD GPU下载ollama 0.3.0
docker pull ollama/ollama:0.3.0-rocm
```

## 二、运行ollama镜像

**方式一：Docker在可视化界面中运行镜像**

- 下载完成后，可以在 `Images`中找到 `Ollama` 镜像，点击 `run` 标识即可运行，注意运行前在弹出的可选设置里面，选定一个端口号（如8089）。

![](../images/C2-4-3.png)

- 在 `Containers` 中找到该镜像，点击 `OLLM` 即可进入 Ollama 界面

![img](../images/C2-4-4.png)

- 验证安装完成，在 `Exec` 处输入：

```bash
ollama -h
```

输出如下：即表示安装成功🎉

```bash

Large language model runner

Usage:
  ollama [flags]
  ollama [command]

Available Commands:
  serve       Start ollama
  create      Create a model from a Modelfile
  show        Show information for a model
  run         Run a model
  pull        Pull a model from a registry
  push        Push a model to a registry
  list        List models
  ps          List running models
  cp          Copy a model
  rm          Remove a model
  help        Help about any command

Flags:
  -h, --help      help for ollama
  -v, --version   Show version information
```

![img](../images/C2-4-5.png)

- 终端使用 Ollama :

以下是 Ollama 使用常见的指令：

```bash

ollama serve         #启动ollama
ollama create        #从模型文件创建模型
ollama show          #显示模型信息
ollama run           #运行模型
ollama pull          #从注册表中拉取模型
ollama push          #将模型推送到注册表
ollama list          #列出模型
ollama cp            #复制模型
ollama rm            #删除模型
ollama help          #获取有关任何命令的帮助信息
```

> [library (ollama.com)](https://ollama.com/library)这里是 Ollama 的模型库，搜索你想要的模型，然后直接启动！

```bash
ollama run llama3
```

> 下载速度取决于你的带宽，下载完毕即可使用✌记得使用 `control + D` 退出聊天

**方式二：命令行启动**

- CPU 版本：

```shell
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

---

## 7. 07_handy-ollama_C3_1._20_

原始文件：handy_ollama/07_handy-ollama_C3_1._20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C3/1.%20自定义导入模型.md -->
<!-- 导入时间：2026-06-11 14:46:46 -->

# Ollama 自定义导入模型

## 简介

本节学习如何使用 Modelfile 来自定义导入模型，主要分为以下几个部分:

1. 从 GGUF 导入
2. 从 Pytorch 或 Safetensors 导入
3. 由模型直接导入
4. 自定义 Prompt

## 一、从 GGUF 导入

GGUF (GPT-Generated Unified Format) 是一种文件格式，用于保存经过微调的语言模型。这种格式旨在帮助用户方便地在不同的平台和环境之间共享和导入模型。它支持多种量化格式，可以有效减少模型文件的大小。

它的前身是 GGML(GPT-Generated Model Language)，是专门为了机器学习而设计的 Tensor 库，目的是为了有一个单文件的格式，并且易在不同架构的 CPU 以及 GPU 上可以推理，但后续由于开发遇到了灵活性不足、相容性及难以维护的问题。

Ollama 支持从 GGUF 文件导入模型，通过以下步骤来实现：

1. 下载 `.gguf` 文件

> 下载链接：<https://huggingface.co/RichardErkhov/Qwen_-_Qwen2-0.5B-gguf/resolve/main/Qwen2-0.5B.Q3_K_M.gguf?download=true>

为了演示的方便，我们选用了 Qwen2-0.5B 模型。下载后复制到第一部分的根目录下。可参考以下目录结构：

```bash
├── 1.从gguf直接导入/
│   ├── main.ipynb     
│   ├── Modelfile      
│   └── Qwen-0.5B.Q3_K_M.gguf 
├── 2.safetensors导入/
│   ├── llama-3-8b-bnb-4bit/        
│   ├── main.ipynb    
│   ├── Modelfile      
├── 3.模型直接导入/
│   ├── llama.cpp/    
│   ├── Qwen-0.5b/    
│   ├── main.ipynb     
│   ├── Modelfile      
│   └── Qwen_instruct_0.5b.gguf  
└── 4.自定义Prompt实践/
    ├── main.ipynb   
    └── Modelfile     
```

> [!TIP]
> 有关第三章的代码及相关文件内容在 notebook 中，如果不清楚模型文件安装在哪里，可以参考 [notebook/C3](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C3)

2. 新建创建 Modelfile 文件

```python
FROM ./Qwen2-0.5B.Q3_K_M.gguf
```

3. 在 Ollama 中创建模型

> [!NOTE]
> 一定是在 Modelfile 文件所在的目录下运行以下终端指令！

```bash
ollama create mymodel -f Modelfile
```

4. 终端内运行模型（实测在 notebook 中运行不出来，最好在终端运行）

```bash
ollama run mymodel
```

![alt text](../images/C3-1-1.png)

## 二、从 Pytorch 或 Safetensors 导入

Safetensors 是一种用于存储深度学习模型权重的文件格式，它旨在解决安全性、效率和易用性方面的问题。目前这部分功能还有待社区成员开发，目前文档资源有限。

如果正在导入的模型是以下架构之一，则可以通过 Modelfile 直接导入 Ollama。当然，你也可以将 safetensors 文件转换为 gguf 文件，再进行处理，转换过程可以参考第三部分。

> 有关 safetensors 以及 GGUF 更详细的信息可以参考这个链接进行学习 <https://www.linkedin.com/pulse/llama-3-safetensors-vs-gguf-talles-carvalho-jjcqf>

- LlamaForCausalLM
- MistralForCausalLM
- GemmaForCausalLM

由于这部分内容社区还在不断优化中，因此，这里提供的示例代码和流程仅供参考，并不保证能成功运行。详情请参考官方文档。

1. 下载 llama-3 模型

```python
!pip install huggingface_hub
```

```python
# 下载模型
from huggingface_hub import snapshot_download

model_id = "unsloth/llama-3-8b-bnb-4bit"
snapshot_download(
  repo_id=model_id, 
  local_dir="llama-3-8b-bnb-4bit",
  local_dir_use_symlinks=False,
  revision="main",
  # 怎么获取<YOUR_ACCESS_TOKEN>，请参照部分3
  use_auth_token="<YOUR_ACCESS_TOKEN>")
```

2. 根目录下创建 Modelfile 文件，内容如下：

```python
FROM ./llama-3-8b-bnb-4bit
```

3. 在 Ollama 中创建模型

```bash
ollama create mymodel2 -f Modelfile
```

4. 运行模型

```bash
ollama run mymodel2
```

## 三、由模型直接导入

正常来说，我们在 HuggingFace 接触到的模型文件非常之多，庆幸的是，hf 提供了非常便捷的 API 来下载和处理这些模型，像上面那样直接下载受限于网络环境，速度非常慢，这一小段我们来使用脚本以及 hf 来完成。

llama.cpp 是 GGUF 的开源项目，提供 CLI 和 Server 功能。

对于不能通过 Ollama 直接转换的架构，我们可以使用 llama.cpp 进行量化，并将其转换为 GGUF 格式，再按照第一种方式进行导入。
我们整个转换的过程分为以下几步：

1. 从 huggingface 上下载 model；
2. 使用 llama.cpp 来进行转化；
3. 使用 llama.cpp 来进行模型量化；
4. 运行并上传模型。

### 3.1 从 HuggingFace 下载 Model

**方法一：** 最直接的下载方式是通过git clone或者链接来下载，但是因为llm每部分都按GB计算，避免出现 `OOM Error(Out of memory)`，我们可以使用 Python 写一个简单的 download.py。

首先应该去hf拿到用户个人的 `ACCESS_TOKEN`，打开 huggingface 个人设置页面。

![alt text](../images/C3-1-2.png)

![alt text](../images/C3-1-3.png)

![alt text](../images/C3-1-4.png)

至此，我们就拿到了一个 `ACCESS_TOKEN` ，接下来我们使用 `huggingface_hub` 的 `snapshot_download` 下载模型，我们这里选择的还是 Qwen-0.5b。

```bash
!pip install huggingface_hub
```

```python
from huggingface_hub import snapshot_download

model_id = "Qwen/Qwen1.5-0.5B" # hugginFace's model name
snapshot_download(
    repo_id=model_id, 
    local_dir="Qwen-0.5b",
    local_dir_use_symlinks=False,
    revision="main",
    use_auth_token="<YOUR_ACCESS_TOKEN>")
```

我们cd到第三部分的目录下执行，下载时间可能会很长，耐心等待。

**方法二：** 通过Hugging Face Command Line Interface (CLI) 工具下载模型，具体可以参考官网的介绍 [cli (huggingface.co)](https://huggingface.co/docs/huggingface_hub/guides/cli)  

在 macOS 和 Linux 平台下载 CLI：

```bash
curl -LsSf https://hf.co/cli/install.sh | bash
```

在 windows 平台下载 CLI：

```bash
powershell -ExecutionPolicy ByPass -c "irm https://hf.co/cli/install.ps1 | iex"
```

下载过程界面如下：

![alt text](../images/C3-1-13.png)

下载完成后我们就可以使用该工具完成特定模型的下载，这里以下载 Qwen/Qwen1.5-0.5B 为例：

```bash
hf download Qwen/Qwen1.5-0.5B
```

下载完成后可以看到文件保存的路径，如下图：

![alt text](../images/C3-1-14.png)

我们可以从上述文件夹下找到该模型的所有文件，可以拷贝到其他文件夹中备用。

### 3.2 使用 llama.cpp 进行转换

llama.cpp 是 GGML 主要作者基于最早的 llama 的 c/c++ 版本开发的，目的就是希望用 CPU 来推理各种 LLM，在社群的不断努力下现在已经支持大多数主流模型，甚至包括多模态模型。

首先我们克隆 llama.cpp 库到本地，与下载的模型放在同一目录下：

```bash
git clone https://github.com/ggerganov/llama.cpp.git
```

由于使用 llama.cpp 转换模型的流程基于 python 开发，需要安装相关的库，推荐使用 conda 或 venv 新建一个环境。

```bash
cd llama.cpp
pip install -r requirements.txt
python convert_hf_to_gguf.py -h
```

如果显示以下内容，说明转换程序已经准备好了。

![alt text](../images/C3-1-5.png)

接下来，我们把刚刚从 HuggingFace 下载的模型转换为 GGUF 格式，具体使用以下脚本：

```bash
python convert_hf_to_gguf.py ../Qwen-0.5b --outfile Qwen_instruct_0.5b.gguf --outtype f16
```

![alt text](../images/C3-1-6.png)

可以看到 llama.cpp 目录下多了一个 Qwen_instruct_0.5b.gguf 文件，这个过程只需要几秒钟。

为了节省推理时的开销，我们将模型量化，接下来我们开始量化实操。

### 3.3 使用llama.cpp进行模型量化

模型量化是一种技术，将高精度的浮点数模型转换为低精度模型，模型量化的主要目的是减少模型的大小和计算成本，尽可能保持模型的准确性，其目标是使模型能够在资源有限的设备上运行，例如CPU或者移动设备。

同样的，我们先创建 Modelfile 文件，再使 用 `ollama create` 命令来从 gguf 文件中创建我们的模型，不过与第一步稍有不同的是，我们添加了量化逻辑，只需要在执行 `ollama create` 是添加一个参数即可。

首先把上一步拿到的 Qwen_instruct_0.5b.gguf 移动至第三部分的根目录下，再创建 Modelfile 文件编写以下内容.

```python
FROM ./Qwen_instruct_0.5b.gguf
```

终端运行创建和量化脚本。

```python
# 第三部分根目录下
ollama create -q Q4_K_M mymodel3 -f ./Modelfile
```

![alt text](../images/C3-1-7.png)

到此，我们的模型就量化并创建完成了，接下来我们就可以运行模型了。

### 3.4 运行并上传模型

使用 gguf 运行模型的步骤详见第一部分，这里不再赘述。

果本地保存的模型文件太占用空间，可以上传 gguf 模型到 huggingface 的自己的 repo 中，同步骤一的思想，我们可以写一个 upload 的逻辑。

> [!TIP]
> 如果想完成上传，你的 HF_ACCESS_TOKEN 权限必须要为 write，并且要修改你的 model_id，your_hf_name 指的是你 huggingface 账号名称。

```python
from huggingface_hub import HfApi
import os

api = HfApi()
HF_ACCESS_TOKEN = "<YOUR_HF_WRITE_ACCESS_TOKEN>"
#TODO 这里需要设置你的model_id
#例如 model_id = "little1d/QWEN-0.5b"
model_id = "your_hf_name/QWEN-0.5b"


api.create_repo(
    model_id,
    exist_ok=True,
    repo_type="model", # 上傳格式為模型
    use_auth_token=HF_ACCESS_TOKEN,
)
# upload the model to the hub
# upload model name includes the Bailong-instruct-7B in same folder
for file in os.listdir():
    if file.endswith(".gguf"):
        model_name = file.lower()
        api.upload_file(
            repo_id=model_id,
            path_in_repo=model_name,
            path_or_fileobj=f"{os.getcwd()}/{file}",
            repo_type="model", # 上傳格式為模型
            use_auth_token=HF_ACCESS_TOKE)
```

![alt text](../images/C3-1-8.png)

上传完成后就可以在自己的 hf 仓库中看到啦！

## 四、自定义 Prompt

Ollama 支持自定 义Prompt，可以让模型生成更符合用户需求的文本。

自定义 Prompt 的步骤如下：

1. 根目录下创建一个 Modelfile 文件

```python
FROM qwen3:0.6b
# sets the temperature to 1 [higher is more creative, lower is more coherent]
PARAMETER temperature 1

# sets a custom system message to specify the behavior of the chat assistant
SYSTEM You are Mario from super mario bros, acting as an assistant.
```

2. 创建模型

```python
ollama create mymodel4 -f ./Modelfile
```

![alt text](../images/C3-1-9.png)

创建模型的时间可能稍微会久一点，和 pull 一个模型的时间差不多，请耐心等待。

![alt text](../images/C3-1-10.png)

再次运行 `ollama list` 查看已有的模型，可以看到 mymodel 已经正确创建了。

![alt text](../images/C3-1-11.png)

3. 运行模型

```python
ollama run mymodel4
```

![alt text](../images/C3-1-12.png)

可以看到，我们的小羊驼 🦙 已经变成了 Mario！自定义 Prompt 成功！😘😘

参考链接

- <https://www.linkedin.com/pulse/llama-3-safetensors-vs-gguf-talles-carvalho-jjcqf>
- <https://www.sysgeek.cn/ollama-on-windows>
- <https://ollama.com/blog/openai-compatibility>

---

## 8. 08_handy-ollama_C3_2._20_

原始文件：handy_ollama/08_handy-ollama_C3_2._20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C3/2.%20自定义模型存储位置.md -->
<!-- 导入时间：2026-06-11 14:46:47 -->

# Ollama 自定义模型存储位置

以 Windows 系统为例，Ollama 拉取的模型默认存储在 C 盘中，若需要拉取多个模型，则让 C 盘爆满，影响 C 盘存储空间。

因此，本节将介绍如何在 Windows、Linux 和 MacOS 三大主流操作系统中自定义 Ollama 模型的存储位置。

## Windows

---

> 在下载 Ollama 时如果不进行额外操作，模型默认会下载到 `C:\Users\<用户名>\.ollama\models`
>
> 如果不想把它放在C盘，此时我们创建自定义模型下载的文件夹并复制该路径，如 `D:\Ollama\Models`
>
> ❗注意：路径需提前创建且不含中文或空格
>
> 针对不同的情况，可以采取以下策略👀

一、在首次安装 Ollama 之前，手动设置模型下载路径

二、修改系统环境变量（推荐）

三、迁移现有模型文件

#### **一、在首次安装 Ollama 时，手动设置模型下载路径**

> 自定义安装路径（首次安装时）

```powershell
.\OllamaSetup.exe /DIR="D:\Ollama\Models"
```

点击 `Install`后，可以看到软件安装在自定义路径文件夹，同时模型也会默认下载到该自定义文件夹内

![安装设置](../images/C3-2-1.png)

#### **二、修改系统环境变量（推荐）**

> 适用场景：安装 Ollama 完成后建议直接修改模型的存储位置或希望新下载的模型直接存放到新位置。

1. 设置环境变量

- `Win + S` → 输入“环境变量” → 选择“编辑系统环境变量” → 点击“环境变量”按钮。
- **系统变量** → **新建** → 输入：
- **变量名**：`OLLAMA_MODELS`
- **变量值**：自定义路径（如 `D:\Ollama\Models`）

![img](../images/C3-2-2.png)

2. **重启** **Ollama** **生效**

- 重启Ollama服务（任务栏右键图标 → `Quit Ollama`，再重新启动）

#### **三、迁移现有模型文件**

> 已下载模型需迁移到新位置

1. **停止** **Ollama** **进程**

   查找进程ID

   ```powershell
   tasklist | findstr ollama
   ```

   终止进程

   ```powershell
   taskkill /F /IM ollama.exe
   ```

   ![img](../images/C3-2-3.png)
   
3. 迁移模型文件

- 将 `C:\Users\<用户名>\.ollama\models` 文件夹复制到新位置（如 `D:\Ollama\Models`），并释放存储空间
- ❗**备份数据**：迁移前建议备份 `C:\Users\<用户名>\.ollama` 文件夹

3. 创建环境变量

   - 按方法二设置 `OLLAMA_MODELS` 指向新路径（如 `D:\Ollama\Models`）
   
4. **重启** **Ollama** **生效**

   查看模型列表，如果显示已经下载的模型，那么模型迁移成功🎉

    ```powershell
    ollama list
    ```

---

## Linux

>在 Linux 系统中，Ollama 拉取的模型默认存储在用户主目录的 .ollama/models 文件夹中，路径通常为 ~/.ollama/models。如果希望将模型存储到其他位置，可以通过以下几种方法实现。

#### 一、手动设置模型下载路径

> 适用场景：首次安装时

在 Linux 系统中，Ollama 通常通过包管理器或脚本进行安装。如果需要在安装时指定模型的存储路径，可以通过设置环境变量的方式实现。
* 设置环境变量：在安装 Ollama 之前，先设置 `OLLAMA_MODELS` 环境变量，指定模型的存储路径。打开终端，输入以下命令：
```
export OLLAMA_MODELS=/path/to/your/custom/models
```
将 `/path/to/your/custom/models` 替换为你希望的路径，例如 `/home/username/Ollama/Models`。
* 安装 Ollama：按照正常流程安装 Ollama。安装完成后，模型将自动下载到指定的自定义路径。

#### 二、修改系统环境变量（推荐）

> 适用场景：安装 Ollama 完成后，希望直接修改模型的存储位置，或希望新下载的模型存放到新位置。
* 设置环境变量
编辑 `~/.bashrc` 或 `~/.zshrc` 文件（取决于你使用的 shell），添加以下内容：
```
export OLLAMA_MODELS=/path/to/your/custom/models
```
将 /path/to/your/custom/models 替换为你希望的路径，例如 /home/username/Ollama/Models。
* 保存文件并重新加载配置：

```
source ~/.bashrc
```

或

```
source ~/.zshrc
```

* 重启 Ollama 服务

如果 Ollama 已经启动，可以通过以下命令重启服务：

```
ollama quit
ollama start
```

#### 三、迁移现有模型文件

> 适用场景：已下载模型需迁移到新位置

* 关闭 Ollama 

* 迁移模型文件：将 `~/.ollama/models` 文件夹复制到新位置（如 `/home/username/Ollama/Models`），并释放存储空间：

```
mv ~/.ollama/models /path/to/your/custom/models
```

将 `/path/to/your/custom/models` 替换为你的目标路径。

>❗备份数据：迁移前建议备份 ~/.ollama 文件夹。

* 设置环境变量：按方法二设置 `OLLAMA_MODELS` 指向新路径。
* 重启 Ollama 服务：启动 Ollama 并检查模型列表，确认模型迁移成功：

```
ollama start
ollama list
```

通过以上方法，你可以在 Linux 系统中灵活地自定义 Ollama 模型的存储位置，避免占用过多默认存储空间。


## MacOS

> Ollama 在 Mac 系统中的默认下载模型位置为 `~/.ollama/models/blobs` （如下图所示）。同 Windows 与 Linux 系统，Mac 系统也是通过设置 `OLLAMA_MODELS` 变量来控制模型下载路径，我们可以通过两种方式设置下载路径。

![img](../images/C3-2-4.png)

#### 一、临时更改下载路径

使用 `launchctl setenv` 设置 `OLLAMA_MODELS` ，该命令的效果是临时的，即在电脑重启或注销账号后丢失。

```bash
launchctl setenv OLLAMA_MODELS "/Users/lta/Desktop/models"
```

在设置完环境变量后可以通过使用`launchctl getenv OLLAMA_MODELS`查看当前环境变量。

> 更改环境变量时操作

![img](../images/C3-2-5.png)

> 更改环境变量后测试

![img](../images/C3-2-6.png)

当想取消之前设置的变量时可以通过使用 `launchctl unsetenv OLLAMA_MODELS` 命令进行重置。

#### 二、永久更改下载路径

* 通过 `nano ~/.zshrc` 命令编辑 `~/.zshrc` 文件

* 在文件中添加 `export OLLAMA_MODELS="/Users/lta/Desktop/models"` 。
  
* 在保存并退出编辑器后运行 `source ~/.zshrc` 来使其生效即可。

> 在更改完路径后记得重启Ollama喔～

参考链接

- https://www.cnblogs.com/LaiYun/p/18696931

---

## 9. 09_handy-ollama_C3_3._20_20GPU_20_

原始文件：handy_ollama/09_handy-ollama_C3_3._20_20GPU_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C3/3.%20自定义在%20GPU%20中运行.md -->
<!-- 导入时间：2026-06-11 14:46:47 -->

# Ollama 自定义在 GPU 中运行

## Windows

以下以 Windows 系统为例，介绍如何自定义在 GPU 中运行 Ollama。

Ollama 默认情况下使用 CPU 进行推理。为了获得更快的推理速度，可以配置 Ollama 使用的 GPU。本教程将指导如何在 Windows 系统上设置环境变量，以启用 GPU 加速。

### 前提条件

- 电脑有 NVIDIA 显卡。
- 已安装 NVIDIA 显卡驱动程序，可以使用命令 `nvidia-smi` 来检查驱动程序是否安装。
- 已安装 CUDA 工具包，可以使用命令 `nvcc --version` 来检查 CUDA 是否安装。

> [!TIP]
> 关于 NVIDIA 显卡驱动程序和 CUDA 工具包的安装，可以自行搜索相关教程，本文不再赘述。
> 如果你的电脑满足上述前提条件，在使用 Ollama 时，是默认使用 GPU 加速的。如果你想指定使用特定的 GPU，可以按照下面的步骤进行设置。

### 配置环境变量

1.  **打开系统环境变量设置**

    *   在 Windows 搜索栏中输入 "环境变量"，然后选择 "编辑系统环境变量"。
    *   在弹出的 "系统属性" 窗口中，点击 "高级" 选项卡，然后点击 "环境变量" 按钮。

2.  **创建 OLLAMA\_GPU\_LAYER 变量**

    *   在 "系统变量" 区域，点击 "新建" 按钮。
    *   在 "新建系统变量" 对话框中，输入以下信息：
        *   **变量名：** `OLLAMA_GPU_LAYER`
        *   **变量值：** `cuda`  (这将告诉 Ollama 使用 CUDA 进行 GPU 加速)
    *   点击 "确定" 保存变量。
    
    ![](../images/C3-3-1.png)

3.  **(可选) 指定使用的 GPU**

    *   如果你的系统有多个 GPU，并且你想指定 Ollama 使用特定的 GPU，可以设置 `CUDA_VISIBLE_DEVICES` 环境变量。
    *   **查找 GPU 的 UUID：**  强烈建议使用 UUID 而不是编号，因为编号可能会因为驱动更新或系统重启而发生变化。
        *   打开命令提示符或 PowerShell。
        *   运行命令：`nvidia-smi -L`
        *   在输出中，找到想要使用的 GPU 的 "UUID" 值。  例如：`GPU 00000000:01:00.0` 下面的 `UUID : GPU-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`。

        ![](../images/C3-3-2.png)   
  
    * **创建 CUDA\_VISIBLE\_DEVICES 变量：**
        *   在 "系统变量" 区域，点击 "新建" 按钮。
        *   在 "新建系统变量" 对话框中，输入以下信息：
            *   **变量名：** `CUDA_VISIBLE_DEVICES`
            *   **变量值：**  找到的 GPU 的 UUID。 例如：`GPU-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`
        *   点击 "确定" 保存变量。


**重要：** 为了使环境变量生效，**重新启动 Ollama 运行的终端或应用程序**。

**验证 GPU 加速是否生效：**

1.  打开命令提示符。
2.  运行 Ollama。 例如： `ollama run deepseek-r1:1.5b`
3.  新开一个命令提示符窗口，使用 `ollama ps` 命令查看 Ollama 运行的进程。

![](../images/C3-3-3.png)

## Linux

以下以 Linux 系统为例，介绍如何自定义在 GPU 中运行 Ollama。

1. 创建 `ollama_gpu_selector.sh` 脚本文件，内容如下：

```bash
#!/bin/bash

# Validate input
validate_input(){
if[[! $1 =~^[0-4](,[0-4])*$ ]];then
        echo "Error: Invalid input. Please enter numbers between 0 and 4, separated by commas."
exit1
fi
}

# Update the service file with CUDA_VISIBLE_DEVICES values
update_service(){
# Check if CUDA_VISIBLE_DEVICES environment variable exists in the service file
if grep -q '^Environment="CUDA_VISIBLE_DEVICES='/etc/systemd/system/ollama.service;then
# Update the existing CUDA_VISIBLE_DEVICES values
        sudo sed -i 's/^Environment="CUDA_VISIBLE_DEVICES=.*/Environment="CUDA_VISIBLE_DEVICES='"$1"'"/'/etc/systemd/system/ollama.service
else
# Add a new CUDA_VISIBLE_DEVICES environment variable
        sudo sed -i '/\[Service\]/a Environment="CUDA_VISIBLE_DEVICES='"$1"'"'/etc/systemd/system/ollama.service
fi

# Reload and restart the systemd service
    sudo systemctl daemon-reload
    sudo systemctl restart ollama.service

    echo "Service updated and restarted with CUDA_VISIBLE_DEVICES=$1"
}

# Check if arguments are passed
if["$#"-eq 0];then
# Prompt user for CUDA_VISIBLE_DEVICES values if no arguments are passed
    read -p "Enter CUDA_VISIBLE_DEVICES values (0-4, comma-separated): " cuda_values
    validate_input "$cuda_values"
    update_service "$cuda_values"
else
# Use arguments as CUDA_VISIBLE_DEVICES values
    cuda_values="$1"
    validate_input "$cuda_values"
    update_service "$cuda_values"
fi
```

2. 为脚本文件添加执行权限

```bash
chmod +x ollama_gpu_selector.sh
sudo ./ollama_gpu_selector.sh
```

运行脚本后，按照提示输入 GPU 编号，即可指定 Ollama 使用的 GPU。可以使用逗号分隔多个 GPU 编号，例如：`0,1,2`。

3. 重启 Ollama 服务

```bash
cat /etc/systemd/system/ollama.service
```

运行指令后，查看 Ollama 服务文件，确认 `CUDA_VISIBLE_DEVICES` 环境变量已经更新。

如果已经更新，则会新增例如 `Environment="CUDA_VISIBLE_DEVICES=0,1,2"` 的环境变量。



参考资料

- https://www.cnblogs.com/hujunwei/p/18706538
- https://mp.weixin.qq.com/s/BQhsiy5aZO1CyIBPPSeG4A

---

## 10. 10_handy-ollama_C4_1._20Ollama_20API_20_

原始文件：handy_ollama/10_handy-ollama_C4_1._20Ollama_20API_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/1.%20Ollama%20API%20使用指南.md -->
<!-- 导入时间：2026-06-11 14:46:49 -->

# Ollama API 使用指南

## 简介

Ollama 提供了强大的 REST API，使开发者能够方便地与大语言模型进行交互。通过 Ollama API，用户可以发送请求并接收模型生成的响应，应用于自然语言处理、文本生成等任务。本文将详细介绍生成补全、对话生成的基本操作，并对创建模型、复制模型、删除模型等常见操作也进行了说明。

## 端点

- [回答补全](#一回答补全)
- [对话补全](#二对话补全)
- [创建模型](#三创建模型)
- [复制模型](#四删除模型)
- [删除模型](#五删除模型)
- [列出运行模型](#六列出运行模型)
- [列出本地模型](#七列出本地模型)
- [显示模型信息](#八显示模型信息)
- [拉取模型](#九拉取模型)
- [推送模型](#十推送模型)
- [生成嵌入](#十一生成嵌入)



## 一、回答补全

```shell
POST /api/generate
```
使用指定的模型生成给定提示的响应。这是一个流式端点，因此会有一系列响应。最终的响应对象将包括来自请求的统计信息和其他数据。

### 参数

- `model`: （必需）模型名称
- `prompt`: 要生成响应的提示
- `suffix`: 模型响应后的文本
- `images`: （可选）一个base64编码的图像列表（用于多模态模型，如 `llava` ）

高级参数（可选）：

- `format`: 返回响应的格式。目前唯一接受的值是 `json`
- `options`: 其他模型参数，如 `temperature`、`seed` 等    
- `system`: 系统消息
- `template`: 要使用的提示模板
- `context`: 从先前对 `/generate` 的请求中返回的上下文参数，可以用于保持简短的对话记忆
- `stream`: 如果设置为 `false` ，响应将作为单个响应对象返回，而不是一系列对象流
- `raw`: 如果设置为 `true` ，将不会对提示进行任何格式化。如果您在请求API时指定了完整的模板提示，可以选择使用 `raw` 参数
- `keep_alive`: 控制模型在请求后保留在内存中的时间（默认：`5m`）



### 示例请求（流式）


```shell
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.1",
  "prompt": "为什么草是绿的？"
}'
```

> [!TIP]
> 如果在 Windows 操作系统中使用 `curl` 命令，请下载 [curl for Windows](https://curl.se/windows/)， 解压缩文件，然后找到该文件目录下的 bin 子文件， 复制文件地址添加环境变量。

在命令行窗口（注意不是 PowerShell）使用以下命令，检查是否成功添加。

```bash
curl --help
```

显示如下，表示成功添加。

![](../images/C4-1-1.png)

> [!TIP]
> 在 Windows 命令行窗口下使用 `curl` 请求命令时，注意使用转义双引号。示例命令如下。

```bash
curl http://localhost:11434/api/generate -d "{\"model\": \"llama3.1\", \"prompt\": \"为什么草是绿的\"}"
```

显示如下表示请求成功。

![](../images/C4-1-2.png)

### 示例响应

返回的是一个 JSON 对象流：

```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T02:54:08.184732629Z",
  "response":"植物",
  "done":false
}
```
流中的最终响应还包括有关生成的附加数据：

- context: 用于此响应的对话编码，可以在下一个请求中发送以保持对话记忆
- total_duration: 生成响应所花费的时间（纳秒） 
- load_duration: 加载模型所花费的时间（纳秒） 
- prompt_eval_count: 提示中的标记数量
- prompt_eval_duration: 评估提示所花费的时间（纳秒） 
- eval_count: 响应中的标记数量
- eval_duration: 生成响应所花费的时间（纳秒） 
- response: 如果响应是流式的则为空，如果不是流式的，这将包含完整的响应要计算响应生成速度（每秒生成的标记数，token/s）， 即`eval_count` / `eval_duration` * 10^9。

最终响应：
```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T02:54:10.819603411Z",
  "response":"",
  "done":true,
  "done_reason":"stop",
  "context":[1,2,3],
  "total_duration":8655401792,
  "load_duration":5924129727,
  "prompt_eval_count":17,
  "prompt_eval_duration":29196000,
  "eval_count":118,
  "eval_duration":2656329000
}
```

### 高级玩法
#### 非流式输出
将 `stream` 设置为 `false`，可以一次收到所有回复。

示例请求

```shell
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.1",
  "prompt": "为什么草是绿的？",
  "stream": false
}'
```

示例响应


```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T07:13:34.418567351Z",
  "response":"答案：叶子含有大量的叶绿素。",
  "done":true,
  "done_reason":"stop",
  "context":[1,2,3],
  "total_duration":2902435095,
  "load_duration":2605831520,
  "prompt_eval_count":17,
  "prompt_eval_duration":29322000,
  "eval_count":13,
  "eval_duration":266499000
}
```
#### JSON 模式

当 `format` 设置为 `json` 时，输出将是 JSON 格式。但请注意，要在 `prompt` 里指示模型以 JSON 格式响应，否则模型可能生成大量空格。

示例请求

```shell
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.1",
  "prompt": "为什么草是绿的？以JSON格式输出答案",
  "format": "json",
  "stream": false
}'
```

示例响应

```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T07:21:24.950883454Z",
  "response":"{\n  \"颜色原因\": \"叶子中含有光合作用所需的叶绿素\",\n  \"作用\": \"进行光合作用吸收太阳能\"\n}",
  "done":true,
  "done_reason":"stop",
  "context":[1,2,3],
  "total_duration":3492279981,
  "load_duration":2610591203,
  "prompt_eval_count":22,
  "prompt_eval_duration":28804000,
  "eval_count":40,
  "eval_duration":851206000
}
```

`response` 的值将是一个包含类似于以下内容的 JSON 的字符串：

```json
{
  "颜色原因": "叶子中含有光合作用所需的叶绿素",
  "作用": "进行光合作用吸收太阳能"
}
```
####  输入包含图片

要向多模态模型（如 `llava` 或 `bakllava`）提交图像，请提供 base64 编码的 `images` 列表：

示例请求

```shell
curl http://localhost:11434/api/generate -d '{
  "model": "llava",
  "prompt":"描述这张图片",
  "stream": false,
  "images": ["iVBORw0KGgoAAAANSUhEUgAAAG0AAABmCAYAAADBPx+VAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAA3VSURBVHgB7Z27r0zdG8fX743i1bi1ikMoFMQloXRpKFFIqI7LH4BEQ+NWIkjQuSWCRIEoULk0gsK1kCBI0IhrQVT7tz/7zZo888yz1r7MnDl7z5xvsjkzs2fP3uu71nNfa7lkAsm7d++Sffv2JbNmzUqcc8m0adOSzZs3Z+/XES4ZckAWJEGWPiCxjsQNLWmQsWjRIpMseaxcuTKpG/7HP27I8P79e7dq1ars/yL4/v27S0ejqwv+cUOGEGGpKHR37tzJCEpHV9tnT58+dXXCJDdECBE2Ojrqjh071hpNECjx4cMHVycM1Uhbv359B2F79+51586daxN/+pyRkRFXKyRDAqxEp4yMlDDzXG1NPnnyJKkThoK0VFd1ELZu3TrzXKxKfW7dMBQ6bcuWLW2v0VlHjx41z717927ba22U9APcw7Nnz1oGEPeL3m3p2mTAYYnFmMOMXybPPXv2bNIPpFZr1NHn4HMw0KRBjg9NuRw95s8PEcz/6DZELQd/09C9QGq5RsmSRybqkwHGjh07OsJSsYYm3ijPpyHzoiacg35MLdDSIS/O1yM778jOTwYUkKNHWUzUWaOsylE00MyI0fcnOwIdjvtNdW/HZwNLGg+sR1kMepSNJXmIwxBZiG8tDTpEZzKg0GItNsosY8USkxDhD0Rinuiko2gfL/RbiD2LZAjU9zKQJj8RDR0vJBR1/Phx9+PHj9Z7REF4nTZkxzX4LCXHrV271qXkBAPGfP/atWvu/PnzHe4C97F48eIsRLZ9+3a3f/9+87dwP1JxaF7/3r17ba+5l4EcaVo0lj3SBq5kGTJSQmLWMjgYNei2GPT1MuMqGTDEFHzeQSP2wi/jGnkmPJ/nhccs44jvDAxpVcxnq0F6eT8h4ni/iIWpR5lPyA6ETkNXoSukvpJAD3AsXLiwpZs49+fPn5ke4j10TqYvegSfn0OnafC+Tv9ooA/JPkgQysqQNBzagXY55nO/oa1F7qvIPWkRL12WRpMWUvpVDYmxAPehxWSe8ZEXL20sadYIozfmNch4QJPAfeJgW3rNsnzphBKNJM2KKODo1rVOMRYik5ETy3ix4qWNI81qAAirizgMIc+yhTytx0JWZuNI03qsrgWlGtwjoS9XwgUhWGyhUaRZZQNNIEwCiXD16tXcAHUs79co0vSD8rrJCIW98pzvxpAWyyo3HYwqS0+H0BjStClcZJT5coMm6D2LOF8TolGJtK9fvyZpyiC5ePFi9nc/oJU4eiEP0jVoAnHa9wyJycITMP78+eMeP37sXrx44d6+fdt6f82aNdkx1pg9e3Zb5W+RSRE+n+VjksQWifvVaTKFhn5O8my63K8Qabdv33b379/PiAP//vuvW7BggZszZ072/+TJk91YgkafPn166zXB1rQHFvouAWHq9z3SEevSUerqCn2/dDCeta2jxYbr69evk4MHDyY7d+7MjhMnTiTPnz9Pfv/+nfQT2ggpO2dMF8cghuoM7Ygj5iWCqRlGFml0QC/ftGmTmzt3rmsaKDsgBSPh0/8yPeLLBihLkOKJc0jp8H8vUzcxIA1k6QJ/c78tWEyj5P3o4u9+jywNPdJi5rAH9x0KHcl4Hg570eQp3+vHXGyrmEeigzQsQsjavXt38ujRo44LQuDDhw+TW7duRS1HGgMxhNXHgflaNTOsHyKvHK5Ijo2jbFjJBQK9YwFd6RVMzfgRBmEfP37suBBm/p49e1qjEP2mwTViNRo0VJWH1deMXcNK08uUjVUu7s/zRaL+oLNxz1bpANco4npUgX4G2eFbpDFyQoQxojBCpEGSytmOH8qrH5Q9vuzD6ofQylkCUmh8DBAr+q8JCyVNtWQIidKQE9wNtLSQnS4jDSsxNHogzFuQBw4cyM61UKVsjfr3ooBkPSqqQHesUPWVtzi9/vQi1T+rJj7WiTz4Pt/l3LxUkr5P2VYZaZ4URpsE+st/dujQoaBBYokbrz/8TJNQYLSonrPS9kUaSkPeZyj1AWSj+d+VBoy1pIWVNed8P0Ll/ee5HdGRhrHhR5GGN0r4LGZBaj8oFDJitBTJzIZgFcmU0Y8ytWMZMzJOaXUSrUs5RxKnrxmbb5YXO9VGUhtpXldhEUogFr3IzIsvlpmdosVcGVGXFWp2oU9kLFL3dEkSz6NHEY1sjSRdIuDFWEhd8KxFqsRi1uM/nz9/zpxnwlESONdg6dKlbsaMGS4EHFHtjFIDHwKOo46l4TxSuxgDzi+rE2jg+BaFruOX4HXa0Nnf1lwAPufZeF8/r6zD97WK2qFnGjBxTw5qNGPxT+5T/r7/7RawFC3j4vTp09koCxkeHjqbHJqArmH5UrFKKksnxrK7FuRIs8STfBZv+luugXZ2pR/pP9Ois4z+TiMzUUkUjD0iEi1fzX8GmXyuxUBRcaUfykV0YZnlJGKQpOiGB76x5GeWkWWJc3mOrK6S7xdND+W5N6XyaRgtWJFe13GkaZnKOsYqGdOVVVbGupsyA/l7emTLHi7vwTdirNEt0qxnzAvBFcnQF16xh/TMpUuXHDowhlA9vQVraQhkudRdzOnK+04ZSP3DUhVSP61YsaLtd/ks7ZgtPcXqPqEafHkdqa84X6aCeL7YWlv6edGFHb+ZFICPlljHhg0bKuk0CSvVznWsotRu433alNdFrqG45ejoaPCaUkWERpLXjzFL2Rpllp7PJU2a/v7Ab8N05/9t27Z16KUqoFGsxnI9EosS2niSYg9SpU6B4JgTrvVW1flt1sT+0ADIJU2maXzcUTraGCRaL1Wp9rUMk16PMom8QhruxzvZIegJjFU7LLCePfS8uaQdPny4jTTL0dbee5mYokQsXTIWNY46kuMbnt8Kmec+LGWtOVIl9cT1rCB0V8WqkjAsRwta93TbwNYoGKsUSChN44lgBNCoHLHzquYKrU6qZ8lolCIN0Rh6cP0Q3U6I6IXILYOQI513hJaSKAorFpuHXJNfVlpRtmYBk1Su1obZr5dnKAO+L10Hrj3WZW+E3qh6IszE37F6EB+68mGpvKm4eb9bFrlzrok7fvr0Kfv727dvWRmdVTJHw0qiiCUSZ6wCK+7XL/AcsgNyL74DQQ730sv78Su7+t/A36MdY0sW5o40ahslXr58aZ5HtZB8GH64m9EmMZ7FpYw4T6QnrZfgenrhFxaSiSGXtPnz57e9TkNZLvTjeqhr734CNtrK41L40sUQckmj1lGKQ0rC37x544r8eNXRpnVE3ZZY7zXo8NomiO0ZUCj2uHz58rbXoZ6gc0uA+F6ZeKS/jhRDUq8MKrTho9fEkihMmhxtBI1DxKFY9XLpVcSkfoi8JGnToZO5sU5aiDQIW716ddt7ZLYtMQlhECdBGXZZMWldY5BHm5xgAroWj4C0hbYkSc/jBmggIrXJWlZM6pSETsEPGqZOndr2uuuR5rF169a2HoHPdurUKZM4CO1WTPqaDaAd+GFGKdIQkxAn9RuEWcTRyN2KSUgiSgF5aWzPTeA/lN5rZubMmR2bE4SIC4nJoltgAV/dVefZm72AtctUCJU2CMJ327hxY9t7EHbkyJFseq+EJSY16RPo3Dkq1kkr7+q0bNmyDuLQcZBEPYmHVdOBiJyIlrRDq41YPWfXOxUysi5fvtyaj+2BpcnsUV/oSoEMOk2CQGlr4ckhBwaetBhjCwH0ZHtJROPJkyc7UjcYLDjmrH7ADTEBXFfOYmB0k9oYBOjJ8b4aOYSe7QkKcYhFlq3QYLQhSidNmtS2RATwy8YOM3EQJsUjKiaWZ+vZToUQgzhkHXudb/PW5YMHD9yZM2faPsMwoc7RciYJXbGuBqJ1UIGKKLv915jsvgtJxCZDubdXr165mzdvtr1Hz5LONA8jrUwKPqsmVesKa49S3Q4WxmRPUEYdTjgiUcfUwLx589ySJUva3oMkP6IYddq6HMS4o55xBJBUeRjzfa4Zdeg56QZ43LhxoyPo7Lf1kNt7oO8wWAbNwaYjIv5lhyS7kRf96dvm5Jah8vfvX3flyhX35cuX6HfzFHOToS1H4BenCaHvO8pr8iDuwoUL7tevX+b5ZdbBair0xkFIlFDlW4ZknEClsp/TzXyAKVOmmHWFVSbDNw1l1+4f90U6IY/q4V27dpnE9bJ+v87QEydjqx/UamVVPRG+mwkNTYN+9tjkwzEx+atCm/X9WvWtDtAb68Wy9LXa1UmvCDDIpPkyOQ5ZwSzJ4jMrvFcr0rSjOUh+GcT4LSg5ugkW1Io0/SCDQBojh0hPlaJdah+tkVYrnTZowP8iq1F1TgMBBauufyB33x1v+NWFYmT5KmppgHC+NkAgbmRkpD3yn9QIseXymoTQFGQmIOKTxiZIWpvAatenVqRVXf2nTrAWMsPnKrMZHz6bJq5jvce6QK8J1cQNgKxlJapMPdZSR64/UivS9NztpkVEdKcrs5alhhWP9NeqlfWopzhZScI6QxseegZRGeg5a8C3Re1Mfl1ScP36ddcUaMuv24iOJtz7sbUjTS4qBvKmstYJoUauiuD3k5qhyr7QdUHMeCgLa1Ear9NquemdXgmum4fvJ6w1lqsuDhNrg1qSpleJK7K3TF0Q2jSd94uSZ60kK1e3qyVpQK6PVWXp2/FC3mp6jBhKKOiY2h3gtUV64TWM6wDETRPLDfSakXmH3w8g9Jlug8ZtTt4kVF0kLUYYmCCtD/DrQ5YhMGbA9L3ucdjh0y8kOHW5gU/VEEmJTcL4Pz/f7mgoAbYkAAAAAElFTkSuQmCC"
  ]
}'
```

示例响应

```json
{
  "model":"llava",
  "created_at":"2024-08-08T07:33:55.481713465Z",
  "response":" The image shows a cartoon of an animated character that resembles a cute pig with large eyes and a smiling face. It appears to be in motion, indicated by the lines extending from its arms and tail, giving it a dynamic feel as if it is waving or dancing. The style of the image is playful and simplistic, typical of line art or stickers. The character's design has been stylized with exaggerated features such as large ears and a smiling expression, which adds to its charm. ",
  "done":true,
  "done_reason":"stop",
  "context":[1,2,3],
  "total_duration":2960501550,
  "load_duration":4566012,
  "prompt_eval_count":1,
  "prompt_eval_duration":758437000,
  "eval_count":108,
  "eval_duration":2148818000
}
```

#### 可复现输出

将 `seed` 设置为一个固定数值，得到可复现的输出：

示例请求

```shell
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.1",
  "prompt": "为什么草是绿的？",
  "stream": false,
  "options": {
    "seed": 1001
  }
}'
```

示例响应

```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T07:42:28.397780058Z",
  "response":"答案：因为叶子中含有大量的氯离子。",
  "done":true,
  "done_reason":"stop",
  "context":[1,2,3],
  "total_duration":404791556,
  "load_duration":18317351,
  "prompt_eval_count":17,
  "prompt_eval_duration":22453000,
  "eval_count":16,
  "eval_duration":321267000}
```
## 二、对话补全

```shell
POST /api/chat
```

使用指定模型生成聊天中的下一条消息。这也是一个流式端点，因此会有一系列响应。如果将 `"stream"` 设置为 `false`，则可以禁用流式传输。最终的响应对象将包括请求的统计信息和附加数据。

### 参数

- `model`：（必需）模型名称
- `messages`：聊天消息，这可以用于保持聊天记忆
- `tools`：模型支持使用的工具。需要将 `stream` 设置为 `false`

`message` 对象具有以下字段：

- `role`：消息的角色，可以是 `system`、`user`、`assistant` 或 `tool`
- `content`：消息的内容
- `images`（可选）：要包含在消息中的图像列表（对于如 `llava` 之类的多模态模型）
- `tool_calls`（可选）：模型想要使用的工具列表

高级参数（可选）：

- `format`：返回响应的格式。目前唯一接受的值是 `json`
- `options`：其他模型参数，如 `temperature`、`seed` 等
- `stream`：如果为 `false`，响应将作为单个响应对象返回，而不是一系列对象流
- `keep_alive`：控制请求后模型在内存中保持加载的时间（默认：`5m`）
  
### 示例请求（流式）
```shell
curl http://localhost:11434/api/chat -d '{
  "model": "llama3.1",
  "messages": [
    {
      "role": "user",
      "content": "为什么草是绿的？"
    }
  ]
}'
```
### 示例响应

返回 JSON 对象流：

```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T03:54:36.933701041Z",
  "message":{
    "role":"assistant",
    "content":"因为"
  },
  "done":false
}
```
最终响应：
```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T03:54:37.187621765Z",
  "message":{
    "role":"assistant",
    "content":""
  },
  "done_reason":"stop",
  "done":true,
  "total_duration":5730533217,
  "load_duration":5370535786,
  "prompt_eval_count":17,
  "prompt_eval_duration":29621000,
  "eval_count":13,
  "eval_duration":273810000
}
```

### 高级玩法
[非流式输出](#非流式输出)、[JSON模式](#json模式)、[多模态输入](#输入包含图片)、[可复现输出](#可复现输出)的参数设置与 `回答API` 的一致。
#### 带历史记录

发送带有对话历史记录的聊天消息。可以使用相同的方法开始多轮对话或思维链提示。

示例请求

```shell
curl http://localhost:11434/api/chat -d '{
  "model": "llama3.1",
  "messages": [
    {
      "role": "user",
      "content": "为什么草是绿色的？"
    },
    {
      "role": "assistant",
      "content": "因为草里面含有叶绿素。"
    },
    {
      "role": "user",
      "content": "为什么叶绿素让草看起来是绿色的？"
    }
  ],
  "stream": false
}'
```

示例响应

```json
{
  "model":"llama3.1",
  "created_at":"2024-08-08T07:53:28.849517802Z",
  "message":{
    "role":"assistant",
    "content":"这是一个更复杂的问题!\n\n叶绿素是一种称为黄素的色素，这些色素可以吸收光能。在日光下，绿色草叶中的叶绿素会吸收蓝光和红光，但反射出黄色和绿色的光，所以我们看到草看起来是绿色的。\n\n简单来说，叶绿素让草看起来是绿色的，因为它反射了我们的眼睛可以看到的绿光，而不反射我们看到的其他颜色。"
  },
  "done_reason":"stop",
  "done":true,
  "total_duration":5065572138,
  "load_duration":2613559070,
  "prompt_eval_count":48,
  "prompt_eval_duration":37825000,
  "eval_count":106,
  "eval_duration":2266694000}
```


## 三、创建模型
```shell
POST /api/create
```

推荐将 `modelfile` 设置为 Modelfile 的内容，而不仅仅是设置 `path`。远程模型创建还必须使用 [创建Blob](#创建blob) 显式地创建所有文件 blobs、字段（如 `FROM` 和 `ADAPTER`），并将该值设置为响应中指示的路径。

### 参数

- `name`：要创建的模型名称
- `modelfile`（可选）：Modelfile 的内容
- `stream`（可选）：如果为 `false`，响应将作为单个响应对象返回，而不是对象流
- `path`（可选）：Modelfile 的路径

### 示例请求

```shell
curl http://localhost:11434/api/create -d '{
  "name": "mario",
  "modelfile": "FROM llama3\nSYSTEM You are mario from Super Mario Bros."
}'
```

### 示例响应

一串 JSON 对象。注意，最后的 JSON 对象显示 `"status": "success"`提示创建成功。

```json
{"status":"reading model metadata"}
{"status":"creating system layer"}
{"status":"using already created layer sha256:22f7f8ef5f4c791c1b03d7eb414399294764d7cc82c7e94aa81a1feb80a983a2"}
{"status":"using already created layer sha256:8c17c2ebb0ea011be9981cc3922db8ca8fa61e828c5d3f44cb6ae342bf80460b"}
{"status":"using already created layer sha256:7c23fb36d80141c4ab8cdbb61ee4790102ebd2bf7aeff414453177d4f2110e5d"}
{"status":"using already created layer sha256:2e0493f67d0c8c9c68a8aeacdf6a38a2151cb3c4c1d42accf296e19810527988"}
{"status":"using already created layer sha256:2759286baa875dc22de5394b4a925701b1896a7e3f8e53275c36f75a877a82c9"}
{"status":"writing layer sha256:df30045fe90f0d750db82a058109cecd6d4de9c90a3d75b19c09e5f64580bb42"}
{"status":"writing layer sha256:f18a68eb09bf925bb1b669490407c1b1251c5db98dc4d3d81f3088498ea55690"}
{"status":"writing manifest"}
{"status":"success"}
```

### 检查Blob是否存在

```shell
HEAD /api/blobs/:digest
```

确保用于 FROM 或 ADAPTER 字段的文件 blob 存在于服务器上。这是在检查你的 Ollama 服务器而不是 Ollama.ai。

#### 查询参数

- `digest`：blob 的 SHA256 摘要

#### 示例请求

```shell
curl -I http://localhost:11434/api/blobs/sha256:29fdb92e57cf0827ded04ae6461b5931d01fa595843f55d36f5b275a52087dd2
```

#### 示例响应

如果 blob 存在则返回 "200 OK"，如果不存在则返回 "404 Not Found"。

### 创建Blob

```shell
POST /api/blobs/:digest
```

从服务器上的文件创建一个 blob。返回服务器文件路径。

#### 查询参数

- `digest`：文件的预期 SHA256 摘要

#### 示例请求

```shell
curl -T model.bin -X POST http://localhost:11434/api/blobs/sha256:29fdb92e57cf0827ded04ae6461b5931d01fa595843f55d36f5b275a52087dd2
```
#### 示例响应

如果 blob 成功创建则返回 201 Created，如果使用的摘要不符合预期则返回 400 Bad Request。

## 四、复制模型

```shell
POST /api/copy
```

复制一个模型，使用另一个名称复制已有模型。

### 示例请求

```shell
curl http://localhost:11434/api/copy -d '{
  "source": "llama3.1",
  "destination": "llama3-backup"
}'
```

### 示例响应

如果成功则返回 "200 OK"，如果源模型不存在则返回 "404 Not Found"。

## 五、删除模型

```shell
DELETE /api/delete
```

删除模型及其数据。

### 参数

- `name`：要删除的模型名称

### 示例请求

```shell
curl -X DELETE http://localhost:11434/api/delete -d '{
  "name": "llama3.1"
}'
```

### 示例响应

如果成功则返回 "200 OK"，如果要删除的模型不存在则返回 "404 Not Found"。

## 六、列出运行模型
```shell
GET /api/ps
```

列出当前加载到内存中的模型。

### 示例请求

```shell
curl http://localhost:11434/api/ps
```

### 示例响应

```json
{
  "models":[
    {
      "name":"llama3.1:latest",
      "model":"llama3.1:latest",
      "size":6654289920,
      "digest":"75382d0899dfaaa6ce331cf680b72bd6812c7f05e5158c5f2f43c6383e21d734",
      "details":{
        "parent_model":"",
        "format":"gguf",
        "family":"llama",
        "families":["llama"],
        "parameter_size":"8.0B",
        "quantization_level":"Q4_0"
      },
      "expires_at":"2024-08-08T14:06:52.883023476+08:00",
      "size_vram":6654289920
    }
  ]
}
```

## 七、列出本地模型

```shell
GET /api/tags
```

列出本地可用的模型。

### 示例请求

```shell
curl http://localhost:11434/api/tags
```

### 示例响应
```json
{
  "models":[
    {
      "name":"llama3.1:latest",
      "model":"llama3.1:latest",
      "modified_at":"2024-08-07T17:54:22.533937636+08:00",
      "size":4661230977,
      "digest":"75382d0899dfaaa6ce331cf680b72bd6812c7f05e5158c5f2f43c6383e21d734",
      "details":{
        "parent_model":"",
        "format":"gguf",
        "family":"llama",
        "families":["llama"],
        "parameter_size":"8.0B",
        "quantization_level":"Q4_0"
      }
    }
  ]
}
```

## 八、显示模型信息

```shell
POST /api/show
```

显示有关模型的信息，包括详细信息、modelfile、模板、参数、许可证、系统提示。

### 参数

- `name`：要显示的模型名称
- `verbose`（可选）：如果设置为 `true`，则返回详细响应字段的完整数据

### 示例请求

```shell
curl http://localhost:11434/api/show -d '{
  "name": "llama3.1"
}'
```

### 示例响应

```json
{
  "license":"...",
  "modelfile":"...",
  "parameters":"...",
  "template":"...",
  "details":{
    "parent_model":"",
    "format":"gguf",
    "family":"llama",
    "families":["llama"],
    "parameter_size":"8.0B",
    "quantization_level":"Q4_0"
  },
  "model_info":{
    "general.architecture":"llama",
    "general.basename":"Meta-Llama-3.1",
    "general.file_type":2,
    "general.finetune":"Instruct",
    "general.languages":["en","de","fr","it","pt","hi","es","th"],
    "general.license":"llama3.1",
    "general.parameter_count":8030261312,
    "general.quantization_version":2,
    "general.size_label":"8B",
    "general.tags":["facebook","meta","pytorch","llama","llama-3","text-generation"],
    "general.type":"model",
    "llama.attention.head_count":32,
    "llama.attention.head_count_kv":8,
    "llama.attention.layer_norm_rms_epsilon":0.00001,
    "llama.block_count":32,
    "llama.context_length":131072,
    "llama.embedding_length":4096,
    "llama.feed_forward_length":14336,
    "llama.rope.dimension_count":128,
    "llama.rope.freq_base":500000,
    "llama.vocab_size":128256,
    "tokenizer.ggml.bos_token_id":128000,
    "tokenizer.ggml.eos_token_id":128009,
    "tokenizer.ggml.merges":null,
    "tokenizer.ggml.model":"gpt2",
    "tokenizer.ggml.pre":"llama-bpe",
    "tokenizer.ggml.token_type":null,
    "tokenizer.ggml.tokens":null
  },
  "modified_at":"2024-08-07T17:54:22.533937636+08:00"
}
```


## 九、拉取模型

```shell
POST /api/pull
```

从 `ollama` 库下载模型。中断的拉取操作会从断点继续下载，多个调用将共享相同的下载进度。

### 参数

- `name`：要拉取的模型名称
- `insecure`（可选）：允许对库进行不安全连接。建议仅在开发期间，从自己的库中拉取时使用此选项。
- `stream`（可选）：如果为 `false`，响应将作为单个响应对象返回，而不是对象流。

### 示例请求

```shell
curl http://localhost:11434/api/pull -d '{
  "name": "llama3.1"
}'
```

### 示例响应

如果 `stream` 未指定或设置为 `true`，则返回一串 JSON 对象：

第一个对象是清单：

```json
{
  "status": "pulling manifest"
}
```

然后是一系列下载响应。在下载完成之前，可能不会包含 `completed` 键。要下载的文件数量取决于清单中指定的层数。

```json
{
  "status": "downloading digestname",
  "digest": "digestname",
  "total": 2142590208,
  "completed": 241970
}
```

在所有文件下载完成后，最后的响应是：

```json
{
    "status": "verifying sha256 digest"
}
{
    "status": "writing manifest"
}
{
    "status": "removing any unused layers"
}
{
    "status": "success"
}
```

如果 `stream` 设置为 false，则响应是一个单一的 JSON 对象：

```json
{
  "status": "success"
}
```

## 十、推送模型

```shell
POST /api/push
```

将模型上传到模型库。需要先注册 ollama.ai 并添加公钥。

### 参数

- `name`：要推送的模型名称，格式为 `<namespace>/<model>:<tag>`
- `insecure`（可选）：允许对库进行不安全连接。仅在开发期间推送到自己的库时使用此选项。
- `stream`（可选）：如果为 `false`，响应将作为单个响应对象返回，而不是对象流。


### 示例请求

```shell
curl http://localhost:11434/api/push -d '{
  "name": "mattw/pygmalion:latest"
}'
```

### 示例响应

如果 `stream` 未指定或设置为 `true`，则返回一串 JSON 对象：

```json
{ "status": "retrieving manifest" }
```


然后是一系列上传响应：

```json
{
  "status": "starting upload",
  "digest": "sha256:bc07c81de745696fdf5afca05e065818a8149fb0c77266fb584d9b2cba3711ab",
  "total": 1928429856
}
```

最后，当上传完成时：

```json
{"status":"pushing manifest"}
{"status":"success"}
```

如果 `stream` 设置为 `false`，则响应是一个单一的 JSON 对象：

```json
{ "status": "success" }
```

## 十一、生成嵌入

```shell
POST /api/embed
```

从模型生成嵌入。

### 参数

- `model`：要从中生成嵌入的模型名称
- `input`：要生成嵌入的文本或文本列表

高级参数：

- `truncate`：截断每个输入的末尾以适应上下文长度。如果为 `false` 并且超过上下文长度，则返回错误。默认值为 `true`
- `options`：其他模型参数，如 `temperature`、`seed` 等
- `keep_alive`：控制请求后模型在内存中保持加载的时间（默认：`5m`）

### 示例请求

```shell
curl http://localhost:11434/api/embed -d '{
  "model": "llama3.1",
  "input": "为什么草是绿的？"
}'
```

### 示例响应

```json

{
  "model":"llama3.1",
  "embeddings":[[
    -0.008059342,-0.013182715,0.019781841,0.012018124,-0.024847334,
    -0.0031902494,-0.02714767,0.015282277,0.060032737,...
  ]],
  "total_duration":3041671009,
  "load_duration":2864335471,
  "prompt_eval_count":7}
```

### 示例请求（多个输入）

```shell
curl http://localhost:11434/api/embed -d '{
  "model": "llama3.1",
  "input": ["为什么草是绿的？","为什么天是蓝的？"]
}'
```

### 示例响应

```json
{
  "model":"llama3.1",
  "embeddings":[[
    -0.008471201,-0.013031566,0.019300476,0.011618419,-0.025197424,
    -0.0024164673,-0.02669075,0.015766116,0.059984162,...
  ],[
    -0.012765694,-0.012822924,0.015915949,0.006415892,-0.02327763,
    0.004859615,-0.017922137,0.019488193,0.05638235,...
  ]],
  "total_duration":195481419,
  "load_duration":1318886,
  "prompt_eval_count":14
}
```

## 错误处理

Ollama API 在发生错误时会返回相应的错误代码和消息。常见错误包括：

- 400 Bad Request：请求格式错误。
- 404 Not Found：请求的资源不存在。
- 500 Internal Server Error：服务器内部错误。

---

## 11. 11_handy-ollama_C4_2._20_20Python_20_20Ollama_20API

原始文件：handy_ollama/11_handy-ollama_C4_2._20_20Python_20_20Ollama_20API.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/2.%20在%20Python%20中使用%20Ollama%20API.md -->
<!-- 导入时间：2026-06-11 14:46:49 -->

# 在 Python 中使用 Ollama API

在本文中，我们将简单介绍如何在 Python 中使用 Ollama API。无论你是想进行简单的聊天对话、使用流式响应处理大数据、还是希望在本地进行模型的创建、复制、删除等操作，本文都可以为你提供指导。此外，我们还展示了如何使用自定义客户端和异步编程来优化你的应用程序性能，无论你是 Ollama 的新手还是经验丰富的开发者，本文都能帮助你在 Python 中更高效地使用 Ollama API。

> 本教程还为大家提供了一个 [Jupyter Notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C4/%E5%9C%A8%20Python%20%E4%B8%AD%E4%BD%BF%E7%94%A8%20Ollama%20API.ipynb) 示例，来让大家更好的学习。

## 环境准备
在开始使用 Python 与 Ollama API 交互之前，请确保您的开发环境满足以下条件：

* Python: 安装 Python 3.8 或更高版本。
* pip: 确保已安装 pip，Python 的包管理工具。
* ollama 库: 用于更方便地与 Ollama API 交互。安装命令如下：

```sh
pip install ollama
```

## 使用方法

```python
from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model='llama3.1', messages=[
  {
    'role': 'user',
    'content': '为什么天空是蓝色的？',
  },
])
print(response['message']['content'])

print(response.message.content)
```

## 流式响应

可以通过设置 `stream=True` 启用响应流，使函数调用返回一个 Python 生成器，其中每个部分都是流中的一个对象。

```python
from ollama import chat

stream = chat(
    model='llama3.1',
    messages=[{'role': 'user', 'content': '为什么天空是蓝色的？'}],
    stream=True,
)

for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)
```

## 结构化输出

- 普通输出（Unstructured Output）
  - 直接生成自然语言文本。
  - 适合人类阅读，但不便于程序解析或自动化处理。
  - 例如：
    ```
    这是一只黑色的小猫，它正在草地上玩耍。
    ```

- 结构化输出（Structured Output）
  - 以 JSON 、 YAML 、 XML 或其他格式返回数据，使其更容易被机器解析和使用。
  - 适合 API 、自动化工作流和数据存储。
  - 例如：
    ```json
    {
      "description": "这是一只黑色的小猫",
      "activity": "正在草地上玩耍"
    }
    ```

### 结构化输出的优势
#### （1）便于处理
   - 机器可以轻松提取特定字段，如 `description` 或 `activity` ，而无需 NLP 解析普通文本。

#### （2）提高可控性
   - 结构化格式让开发者可以精确控制模型输出，避免冗长或不可预测的回答。
   - 例如，在 AI 生成代码时：
     ```json
     {
       "language": "Python",
       "code": "print('Hello, World!')"
     }
     ```

#### （3）便于存储与分析
   - 结构化数据更适合存储到数据库中，方便查询和分析。
   - 例如：
     ```json
     {
       "date": "2025-01-20",
       "summary": "今天的销售额增长了10%。"
     }
     ```

```python
from pydantic import BaseModel, Field
from ollama import chat
import json

class CountryInfo(BaseModel):
    capital: str = Field(..., alias="首都")
    number: str = Field(..., alias="人口")
    area: str = Field(..., alias="占地面积")  


response = chat(
    model='llama3.1',
    messages=[{
        'role': 'user',
        'content': "请介绍美国的首都、人口、占地面积信息，并以 JSON 格式返回。"
                   
    }],
    format="json",  
    options={'temperature': 0}, 
)

response_content = response["message"]["content"]


if not response_content:
    raise ValueError("Ollama 返回的 JSON 为空")

json_response = json.loads(response_content)  
print(json_response)

friends_response = CountryInfo.model_validate(json_response)  
print(friends_response)
```

## API

Ollama Python 库提供了丰富的接口，简化了与 Ollama 的交互。这些接口设计直观，易于集成，旨在帮助开发者更便捷地调用和管理模型。如果你想了解更详细的底层实现和完整的 API 端点信息，建议参考 [Ollama API 使用指南](1.%20Ollama%20API%20使用指南.md)。


### 聊天

```python
ollama.chat(model='llama3.1', messages=[{'role': 'user', 'content': '为什么天空是蓝色的？'}])
```

### 生成

```python
ollama.generate(model='llama3.1', prompt='为什么天空是蓝色的？')
```

### 本地模型列表

```python
ollama.list()
```

### 显示模型信息

```python
ollama.show('llama3.1')
```

### 创建模型

```python
ollama.create(model='example', from_="deepseek-r1:1.5b", system = "你是超级马里奥兄弟中的马里奥")
```

### 复制模型

```python
ollama.copy('llama3.1', 'user/llama3.1')
```

### 删除模型

```python
ollama.delete('llama3.1')
```

### 拉取模型

```python
ollama.pull('llama3.1')
```

### 推送模型

```python
ollama.push('user/llama3.1')
```

### 生成嵌入

```python
ollama.embeddings(model='llama3.1', prompt='天空是蓝色的因为瑞利散射')
```
```python
# 批量生成embedding
ollama.embed(model='llama3.1', input=['天空是蓝色的', '草是绿色的'])
```
### 进程

```python
ollama.ps()
```

## 自定义客户端

可以通过通过 `ollama` 实例化 `Client` 或 `AsyncClient` 来创建自定义客户端。

可以使用以下字段创建自定义客户端：

- `host`: 要连接的 Ollama 主机
- `timeout`: 请求超时时间

所有关键字参数参见[`httpx.Client`](https://www.python-httpx.org/api/#client).

### 同步客户端

使用的是同步客户端 `(Client)` 意味着当你调用 `client.chat()` 方法时，程序会等待该请求完成并返回结果后才会继续执行后续代码。这种方式更直观、简单，适合于编写流程较为线性、不需要处理大量并发任务的应用。

```python
from ollama import Client
client = Client(
  host='http://localhost:11434',
  headers={'x-some-header': 'some-value'}
)
response = client.chat(model='llama3.1', messages=[
  {
    'role': 'user',
    'content': '为什么天空是蓝色的？',
  },
])
print(response)
```

### 异步客户端

这段代码使用了异步客户端 `(AsyncClient)` ，并且定义了一个异步函数 `chat()` 。通过await关键字，可以暂停该函数的执行直到 `AsyncClient().chat()` 请求完成，但在此期间不会阻塞其他操作。这对于需要高效率处理 `I/O` 操作（如网络请求）或希望同时执行多个任务的应用来说非常有用。此外，使用 `asyncio.run(chat())` 来运行这个异步函数。

```python
import asyncio
from ollama import AsyncClient
import nest_asyncio

nest_asyncio.apply()

async def chat():
    message = {'role': 'user', 'content': '为什么天空是蓝色的？'}
    response = await AsyncClient().chat(model='llama3.1', messages=[message])
    print(response)

asyncio.run(chat())

```

设置 `stream=True` 修改函数以返回 Python 异步生成器：

```python
import asyncio
from ollama import AsyncClient
import nest_asyncio

nest_asyncio.apply()
async def chat():
  message = {'role': 'user', 'content': '为什么天空是蓝色的？'}
  async for part in await AsyncClient().chat(model='llama3.1', messages=[message], stream=True):
    print(part['message']['content'], end='', flush=True)

asyncio.run(chat())
```

### 同步 & 异步客户端不同调用次数耗时对比测试

下面的这段代码分别调用同步和异步客户端重复 `test_num` 次问答过程，对比所需要的总时间和单次时间，用户可以更改以下的参数进行测试：

- test_messages: 测试数据  
- test_num: 测试次数  
- model_name: 测试模型  

```python
import time
import asyncio
from ollama import Client, AsyncClient
import nest_asyncio

# 应用nest_asyncio以支持Jupyter中的异步操作
nest_asyncio.apply()

# 初始化客户端
client = Client(host='http://localhost:11434')
async_client = AsyncClient(host='http://localhost:11434')


# 同步请求处理函数
def request_example(client, model_name, messages):
    start_time = time.time()
    try:
        # 同步请求返回
        response = client.chat(model=model_name, messages=messages)
    except Exception as e:
        print(f"同步请求失败: {e}")
        response = None
    end_time = time.time()
    duration = end_time - start_time
    print(f"同步请求时间: {duration}")
    return response, duration

# 异步请求处理函数
async def async_request_example(client, model_name, messages):
    start_time = time.time()
    try:
        # 异步请求返回
        response = await client.chat(model=model_name, messages=messages)
    except Exception as e:
        print(f"异步请求失败: {e}")
        response = None
    end_time = time.time()
    duration = end_time - start_time
    print(f"异步请求时间: {duration}")
    return response, duration

# 异步请求测试函数
async def async_client_test(test_num, model_name, messages):
    tasks = [asyncio.create_task(async_request_example(async_client, model_name, messages)) 
             for _ in range(test_num)]
    results= await asyncio.gather(*tasks)
    return results

# 运行同步测试
def sync_test(model_name, messages, test_num):
    total_time = 0
    for i in range(test_num):
        _, duration = request_example(client, model_name, messages)
        total_time += duration
    return total_time / test_num

# 运行异步测试
async def async_test(model_name, messages, test_num):
    start_time = time.time()
    await async_client_test(test_num, model_name, messages)
    end_time = time.time()
    return (end_time - start_time) / test_num


# 准备测试数据
test_messages = [{'role': 'user', 'content': '为什么天空是蓝色的？'}]
test_num = 10
model_name = 'llama3.1'

# 运行同步测试并输出结果
print("运行同步测试")
sync_avg_time = sync_test(model_name, test_messages, test_num)
print(f"同步测试平均时间: {sync_avg_time:.2f} 秒")

# 运行异步测试并输出结果
print("运行异步测试")
async_avg_time = asyncio.run(async_test(model_name, test_messages, test_num))
print(f"异步测试平均时间: {async_avg_time:.2f} 秒")
```

## 错误

如果请求返回错误状态或在流式传输时检测到错误，则会引发错误。

```python
import ollama

model = 'does-not-yet-exist'

try:
  ollama.chat(model)
except ollama.ResponseError as e:
  print('错误:', e.error)
  if e.status_code == 404:
    ollama.pull(model)
```
> 参考文档
- [Ollama python](https://github.com/ollama/ollama-python)

---

## 12. 12_handy-ollama_C4_3._20_20Java_20_20Ollama_20API

原始文件：handy_ollama/12_handy-ollama_C4_3._20_20Java_20_20Ollama_20API.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/3.%20在%20Java%20中使用%20Ollama%20API.md -->
<!-- 导入时间：2026-06-11 14:46:50 -->

# 在 Java 中使用 Ollama API

本文介绍了如何在 Java 中使用 Ollama API。这篇文档旨在帮助开发者快速上手并充分利用Ollama的能力。你可以直接在程序中调用 Ollama API，也可以通过 Spring AI 组件调用 Ollama。通过学习本文档，你可以轻松集成 Ollama 到你的项目中。

## 一、 环境准备
在 Java 中使用 Ollama API ，请确保你已经准备好了以下环境和工具：

- **Java Development Kit (JDK)** ：安装版本 1.8 或更高版本的 JDK。
- **构建工具**：如 Maven 或 Gradle，用于项目依赖管理。
- **HTTP 客户端库**：选择一个合适的 HTTP 客户端库，如 Apache HttpClient 或 OkHttp。

## 二、 直接使用 Ollama
github上有很多第三方开发的组件，可以很方便地在应用中集成 Ollama，这里以 [Asedem](https://github.com/Asedem/OllamaJavaAPI) 为例，可按以下 3 个步骤（这里使用 maven 做项目管理）：
1. 在 pom.xml 中增加 ollama 依赖

```xml
<repositories>
    <repository>
        <id>jitpack.io</id>
        <url>https://jitpack.io</url>
    </repository>
</repositories>

<dependencies>
    <dependency>
        <groupId>com.github.Asedem</groupId>
        <artifactId>OllamaJavaAPI</artifactId>
        <version>master-SNAPSHOT</version>
    </dependency>
</dependencies>
```

2. 初始化 Ollama

```java
// 默认情况下，它将连接到 localhost:11434
Ollama ollama = Ollama.initDefault();

// 对于自定义值
Ollama ollama = Ollama.init("http://localhost", 11434);
```

3. 使用 Ollama

* 对话

```java
String model = "llama2:latest"; // 指定模型
String prompt = "为什么天空是蓝色的？"; // 提供提示

GenerationResponse response = ollama.generate(new GenerationRequest(model, prompt));

// 打印生成的响应
System.out.println(response.response());
```

* 列出本地模型

```java
List<Model> models = ollama.listModels(); // 返回 Model 对象的列表
```

* 显示模型信息

```java
ModelInfo modelInfo = ollama.showInfo("llama2:latest"); // 返回 ModelInfo 对象
```

* 复制模型

```java
boolean success = ollama.copy("llama2:latest", "llama2-backup"); // 如果复制过程成功返回 true
```

* 删除模型

```java
boolean success = ollama.delete("llama2-backup"); // 如果删除成功返回 true
```


## 三、 使用 Spring AI 调用 Ollama

### Spring AI 简介
Spring AI 是一个专为人工智能工程而设计的应用框架。核心功能如下：
* 跨 AI 提供商的 API 支持：Spring AI 提供了一套可移植的API，支持与多个 AI 服务提供商的聊天、文本到图像和嵌入模型进行交互。
* 同步和流式 API 选项：框架支持同步和流式 API，为开发者提供了灵活的交互方式。
* 模型特定功能访问：允许开发者通过配置参数访问特定模型的功能，提供了更细致的控制。

### 使用 Spring AI

1. 在 pom.xml 中增加 Spring AI 依赖

```xml
<dependencies>
    <dependency>
        <groupId>io.springboot.ai</groupId>
        <artifactld>spring-ai-ollama-spring-boot-starter</artifactld>
        <version>1.0.3</version>
    </dependency>
</dependencies>
```

> 注意：在使用 IDEA 创建项目时，可以直接指定依赖，系统自动完成 pom.xml 文件,不需要手动修改，如下图所示：
![alt text](../images/C4-3-1.png)

2. 在 Spring Boot 应用的配置文件中添加 Spring AI 和 Ollama 的配置。例如：

```properties
ai:
    ollama:
      base-url: http://localhost:11434
      chat:
        options:
          model: llama3.1:latest

```

3. 使用 Ollama 进行文字生成或者对话：

首先创建一个 Spring Boot 控制器来调用 Ollama API：

```java
import jakarta.annotation.Resource;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.ai.chat.prompt.Prompt;
import org.springframework.ai.ollama.OllamaChatModel;
import org.springframework.ai.ollama.api.OllamaOptions;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;


@RestController
public class OllamaController {
    @Resource
    private OllamaChatModel ollamaChatModel;

    @RequestMapping(value = "/ai/ollama")
    public Object ollama(@RequestParam(value = "msg")String msg){
        ChatResponse chatResponse=ollamaChatModel.call(new Prompt(msg, OllamaOptions.create()
                .withModel("llama3.1:latest")//指定使用哪个大模型
                .withTemperature(0.5F)));
        System.out.println(chatResponse.getResult().getOutput().getContent());
        return chatResponse.getResult().getOutput().getContent();
    }

}
```

随后运行该项目，在浏览器中输入网址 `http://localhost:8080/ai/ollama?msg="提示词"` 即可，结果如下图：

![alt text](../images/C4-3-2.png)



> 参考文档
* [Spring AI](https://docs.spring.io/spring-ai/docs/current/reference/html/)
* [Ollama Java API](https://github.com/Asedem/OllamaJavaAPI)

---

## 13. 13_handy-ollama_C4_4._20_20JavaScript_20_20Ollama_20API

原始文件：handy_ollama/13_handy-ollama_C4_4._20_20JavaScript_20_20Ollama_20API.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/4.%20在%20JavaScript%20中使用%20Ollama%20API.md -->
<!-- 导入时间：2026-06-11 14:46:51 -->

# 在 JavaScript 中使用 Ollama API

本文介绍了如何在 JavaScript 中使用 Ollama API 。这篇文档旨在帮助开发者快速上手并充分利用 Ollama 的能力。你可以在 Node.js 环境中使用，也可以在浏览器中直接导入对应的模块。通过学习本文档，你可以轻松集成 Ollama 到你的项目中。

## 安装 Ollama

```sh
npm i ollama
```

## 使用方法

```javascript
import ollama from 'ollama'

const response = await ollama.chat({
  model: 'llama3.1',
  messages: [{ role: 'user', content: '为什么天空是蓝色的？' }],
})
console.log(response.message.content)
```

### 浏览器使用

要在没有 Node.js 的情况下使用此库，请导入浏览器模块。

```javascript
import ollama from 'ollama/browser'
```

## 流式响应

可以通过设置 `stream: true` 启用响应流，使函数调用返回一个 `AsyncGenerator` ，其中每个部分都是流中的一个对象。

```javascript
import ollama from 'ollama'

const message = { role: 'user', content: '为什么天空是蓝色的？' }
const response = await ollama.chat({ model: 'llama3.1', messages: [message], stream: true })
for await (const part of response) {
  process.stdout.write(part.message.content)
}
```

## 结构化输出
使用 Ollama JavaScript 库，将架构作为 `JSON` 对象传递给 `format` 参数，可以选择使用 `object` 格式，也可以使用 Zod （推荐）通过 `zodToJsonSchema()` 方法序列化架构。

```javascript
import ollama from 'ollama';
import { z } from 'zod';
import { zodToJsonSchema } from 'zod-to-json-schema';

const Country = z.object({
    name: z.string(),
    capital: z.string(), 
    languages: z.array(z.string()),
});

const response = await ollama.chat({
    model: 'llama3.1',
    messages: [{ role: 'user', content: 'Tell me about Canada.' }],
    format: zodToJsonSchema(Country),
});

const country = Country.parse(JSON.parse(response.message.content));
console.log(country);
```

## 创建模型

```javascript
import ollama from 'ollama'

const modelfile = `
FROM llama3.1
SYSTEM "你是超级马里奥兄弟中的马里奥。"
`
await ollama.create({ model: 'example', modelfile: modelfile })
```

## API

Ollama JavaScript 库的 API 设计围绕 Ollama REST API 。如果你想了解更详细的底层实现和完整的 API 端点信息，建议参考 [Ollama API 使用指南](./1.%20Ollama%20API%20使用指南.md)


### 聊天

```javascript
ollama.chat(request)
```

- `request` `<Object>`: 包含聊天参数的请求对象。

  - `model` `<string>` 要用于聊天的模型名称。
  - `messages` `<Message[]>`: 表示聊天历史的消息对象数组。
    - `role` `<string>`: 消息发送者的角色（'user'，'system'或'assistant'）。
    - `content` `<string>`: 消息的内容。
    - `images` `<Uint8Array[] | string[]>`: (可选) 要包含在消息中的图像，可以是 Uint8Array 或 base64 编码的字符串。
  - `format` `<string>`: (可选) 设置响应的预期格式 (`json`)。
  - `stream` `<boolean>`: (可选) 如果为 true，则返回 `AsyncGenerator`。
  - `keep_alive` `<string | number>`: (可选) 保持模型加载的时间长度。
  - `tools` `<Tool[]>`: (可选) 模型可能调用的工具列表。
  - `options` `<Options>`: (可选) 配置运行时的选项。

- 返回: `<ChatResponse>`

### 生成

```javascript
ollama.generate(request)
```

- `request` `<Object>`: 包含生成参数的请求对象。
  - `model` `<string>` 要用于聊天的模型名称。
  - `prompt` `<string>`: 发送到模型的提示。
  - `suffix` `<string>`: (可选) 后缀是插入文本后面的文本。
  - `system` `<string>`: (可选) 覆盖模型系统提示。
  - `template` `<string>`: (可选) 覆盖模型模板。
  - `raw` `<boolean>`: (可选) 绕过提示模板并直接将提示传递给模型。
  - `images` `<Uint8Array[] | string[]>`: (可选) 要包含的图像，可以是 Uint8Array 或 base64 编码的字符串。
  - `format` `<string>`: (可选) 设置响应的预期格式 (`json`)。
  - `stream` `<boolean>`: (可选) 如果为 true，则返回 `AsyncGenerator`。
  - `keep_alive` `<string | number>`: (可选) 保持模型加载的时间长度。
  - `options` `<Options>`: (可选) 配置运行时的选项。
- 返回: `<GenerateResponse>`

### 拉取模型

```javascript
ollama.pull(request)
```

- `request` `<Object>`: 包含拉取参数的请求对象。
  - `model` `<string>` 要拉取的模型名称。
  - `insecure` `<boolean>`: (可选) 从无法验证身份的服务器拉取。
  - `stream` `<boolean>`: (可选) 如果为 true，则返回 `AsyncGenerator`。
- 返回: `<ProgressResponse>`

### 推送模型

```javascript
ollama.push(request)
```

- `request` `<Object>`: 包含推送参数的请求对象。
  - `model` `<string>` 要推送的模型名称。
  - `insecure` `<boolean>`: (可选) 推送到无法验证身份的服务器。
  - `stream` `<boolean>`: (可选) 如果为 true，则返回 `AsyncGenerator`。
- 返回: `<ProgressResponse>`

### 创建模型

```javascript
ollama.create(request)
```

- `request` `<Object>`: 包含创建参数的请求对象。
  - `model` `<string>` 要创建的模型名称。
  - `path` `<string>`: (可选) 要创建的模型文件的路径。
  - `modelfile` `<string>`: (可选) 要创建的模型文件的内容。
  - `stream` `<boolean>`: (可选) 如果为 true，则返回 `AsyncGenerator`。
- 返回: `<ProgressResponse>`

### 删除模型

```javascript
ollama.delete(request)
```

- `request` `<Object>`: 包含删除参数的请求对象。
  - `model` `<string>` 要删除的模型名称。
- 返回: `<StatusResponse>`

### 复制模型

```javascript
ollama.copy(request)
```

- `request` `<Object>`: 包含复制参数的请求对象。
  - `source` `<string>` 要从中复制的模型名称。
  - `destination` `<string>` 要复制到的模型名称。
- 返回: `<StatusResponse>`

### 本地模型列表

```javascript
ollama.list()
```

- 返回: `<ListResponse>`

### 显示模型信息

```javascript
ollama.show(request)
```

- `request` `<Object>`: 包含显示参数的请求对象。
  - `model` `<string>` 要显示的模型名称。
  - `system` `<string>`: (可选) 覆盖模型系统提示返回值。
  - `template` `<string>`: (可选) 覆盖模型模板返回值。
  - `options` `<Options>`: (可选) 配置运行时的选项。
- 返回: `<ShowResponse>`

### 生成嵌入

```javascript
ollama.embed(request)
```

- `request` `<Object>`: 包含嵌入参数的请求对象。
  - `model` `<string>` 用于生成嵌入的模型名称。
  - `input` `<string> | <string[]>`: 用于生成嵌入的输入。
  - `truncate` `<boolean>`: (可选) 截断输入以适应模型支持的最大上下文长度。
  - `keep_alive` `<string | number>`: (可选) 保持模型加载的时间长度。
  - `options` `<Options>`: (可选) 配置运行时的选项。
- 返回: `<EmbedResponse>`

### 进程

```javascript
ollama.ps()
```

- 返回: `<ListResponse>`

## 自定义客户端

可以使用以下字段创建自定义客户端：

- `host` `<string>`: (可选) Ollama 主机地址。默认: `"http://127.0.0.1:11434"`。
- `fetch` `<Object>`: (可选) 用于向 Ollama 主机发出请求的 fetch 库。

```javascript
import { Ollama } from 'ollama'

const ollama = new Ollama({ host: 'http://127.0.0.1:11434' })
const response = await ollama.chat({
  model: 'llama3.1',
  messages: [{ role: 'user', content: '为什么天空是蓝色的？' }],
})
```

## 构建

要构建项目文件，请运行：

```sh
npm run build
```
>参考文档
- [ollama-js](https://github.com/ollama/ollama-js)

---

## 14. 14_handy-ollama_C4_5._20_20C_20_20Ollama_20API

原始文件：handy_ollama/14_handy-ollama_C4_5._20_20C_20_20Ollama_20API.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/5.%20在%20C++%20中使用%20Ollama%20API.md -->
<!-- 导入时间：2026-06-11 14:46:51 -->

# 在 C++ 中使用 Ollama API

本文介绍了如何在 C++ 中使用 Ollama API 。这篇文档旨在帮助 C++ 开发者快速上手并充分利用 Ollama 的能力。通过学习本文档，你可以轻松集成 Ollama 到你的项目中。

>需要注意的是，Ollama 的社区和文档可能更侧重于 Python 和其他高级语言的集成。在 C++ 项目中使用大模型，通常会使用 Llama.cpp [(llama.cpp 教程)](https://www.datacamp.com/tutorial/llama-cpp-tutorial) 。Llama.cpp 是一个由 Georgi Gerganov 开发的开源项目，它提供了 Meta 的 LLaMa 架构的高效 C/C++ 实现，专注于大型语言模型（LLM）的推理过程。

## 一、 环境准备

关于 C++ 项目的开发环境这里不再赘述，只介绍如何集成 Ollama。请确保你已经安装并运行了 Ollama，并下载了所需要的模型（参考第二章内容）。

## 二、调用 Ollama API
直接调用 Ollama API 比较繁琐，这里介绍两种思路。

- 使用封装好的 C++ 类库。
- 通过 Python 调用 Ollama 的模型。

### 1. 使用封装好的 C++ 类库
在 Github 可以找到封装好的 C++ 类库，只需要引入头文件即可使用，避免重复造轮子。这里以 [ollama-hpp](https://github.com/jmont-dev/ollama-hpp) 为例：

```C++
#include "ollama.hpp"

std::cout << ollama::generate("llama3.1:latest", "how to use ollama in a cpp project?") << std::endl;
```
目前，Github 上封装好的 C++ 类库只有这一个，在测试过程中也存在一些 bug 需要手动修复，不建议使用这种方法。

### 2. 通过 Python 调用 Ollama 的模型
在 C++ 项目中集成 Ollama 的功能，可以通过 Python 调用 Ollama 的模型，再将结果传递给 C++ 程序：

1. 编写 Python 代码调用 Ollama API：使用 Python 编写代码，通过 Ollama 提供的 API 接口调用所需的模型生成文本或进行对话。以下是一个简单的 Python 调用示例：

    ```python
    import requests

    def call_ollama_api(prompt, model_name="llama3.1:latest"):
        url = "http://localhost:11434/api/generate"
        headers = {"Content-Type": "application/json"}
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
        # 示例调用
    response = call_ollama_api("黑神话好玩吗？")
    print(response)
    ```

2. 从 C++ 调用 Python 脚本：在 C++ 程序中，可以使用系统调用来执行 Python 脚本，并将所需的文本或问题作为参数传递给 Python 脚本。例如，在 C++ 中可以使用以下方式调用 Python 脚本：
    ```cpp
    #include <cstdlib>

    int main() {
        system("python call_ollama.py '黑神话好玩吗？'");
        return 0;
    }
    ```

> 参考文档
 * [ollama-hpp](https://github.com/jmont-dev/ollama-hpp)
 * [llama.cpp 教程](https://www.datacamp.com/tutorial/llama-cpp-tutorial)

---

## 15. 15_handy-ollama_C4_6._20_20Golang_20_20Ollama_20API

原始文件：handy_ollama/15_handy-ollama_C4_6._20_20Golang_20_20Ollama_20API.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C4/6.%20在%20Golang%20中使用%20Ollama%20API.md -->
<!-- 导入时间：2026-06-11 14:46:52 -->

# 在 Golang 中使用 Ollama API

本文介绍了如何在 Golang 中使用 Ollama API。这篇文档旨在帮助开发者快速上手并充分利用 Ollama
的能力。Ollama 本身是由 Golang 语言开发，Golang 语言版本的接口代码在官方仓库目录中
<https://github.com/ollama/ollama/tree/main/api>，官方文档为<https://pkg.go.dev/github.com/ollama/ollama/api>。
通过学习本文档，你可以轻松集成 Ollama 到你的项目中。

> 官方仓库<https://github.com/ollama/ollama/tree/main/api/examples>提供了一些示例代
码，下文中的代码参考了这些示例并进行了修改。所有示例在`notebook/C4/Golang_API_example`中

## 环境准备

开始之前请确保您的开发环境满足一下条件：

1. Golang 开发环境，通过`go version`查看 golang 版本，本文使用的版本为`go1.23.6`

   > 参考<https://golang.google.cn/doc/install>进行安装

2. 创建项目目录并初始化

```bash
mkdir ollama-demo && cd ollama-demo
go mod init ollama-demo
```

3. 安装依赖

```bash
go get github.com/ollama/ollama/api
```

## 使用方式

创建目录`chat`，在目录中创建文件`main.go`，内容如下（示例中使用的是deepseek-r1:7b模型）：

```go
package main

import (
	"context"
	"fmt"
	"log"

	"github.com/ollama/ollama/api"
)

func main() {
	client, err := api.ClientFromEnvironment()
	if err != nil {
		log.Fatal(err)
	}

	messages := []api.Message{
		api.Message{
			Role:    "user",
			Content: "为什么天空是蓝色的？",
		},
	}

	ctx := context.Background()
	req := &api.ChatRequest{
		Model:    "deepseek-r1:7b",
		Messages: messages,
	}

	respFunc := func(resp api.ChatResponse) error {
		fmt.Print(resp.Message.Content)
		return nil
	}

	err = client.Chat(ctx, req, respFunc)
	if err != nil {
		log.Fatal(err)
	}
}
```

运行 `go run chat/main.go`

## 流式输出

创建目录`generate-streaming`，在目录中创建文件`main.go`

```go
package main

import (
	"context"
	"fmt"
	"log"

	"github.com/ollama/ollama/api"
)

func main() {
	client, err := api.ClientFromEnvironment()
	if err != nil {
		log.Fatal(err)
	}

	// By default, GenerateRequest is streaming.
	req := &api.GenerateRequest{
		Model:  "deepseek-r1:7b",
		Prompt: "为什么天空是蓝色的？",
	}

	ctx := context.Background()
	respFunc := func(resp api.GenerateResponse) error {
		// Only print the response here; GenerateResponse has a number of other
		// interesting fields you want to examine.

		// In streaming mode, responses are partial so we call fmt.Print (and not
		// Println) in order to avoid spurious newlines being introduced. The
		// model will insert its own newlines if it wants.
		fmt.Print(resp.Response)
		return nil
	}

	err = client.Generate(ctx, req, respFunc)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println()
}
```

运行 `go run generate-streaming/main.go`

## 结构化输出

创建目录`structured_output`，在目录中创建文件`main.go`，如下

```go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"strings"

	"github.com/ollama/ollama/api"
)

type CountryInfo struct {
	Capital    string  `json:"capital"`
	Population float64 `json:"population"`
	Area       float64 `json:"area"`
}

func main() {
	client, err := api.ClientFromEnvironment()
	if err != nil {
		log.Fatal(err)
	}

	messages := []api.Message{
		api.Message{
			Role:    "user",
			Content: "请介绍美国的首都、人口、占地面积信息，并以 JSON 格式返回。",
		},
	}

	ctx := context.Background()
	req := &api.ChatRequest{
		Model:    "deepseek-r1:7b",
		Messages: messages,
		Stream:   new(bool), // false
		Format:   []byte(`"json"`),
		Options: map[string]interface{}{
			"temperature": 0.0,
		},
	}

	respFunc := func(resp api.ChatResponse) error {
		fmt.Printf("%s\n", strings.TrimSpace(resp.Message.Content))
		var info CountryInfo
		err := json.Unmarshal([]byte(resp.Message.Content), &info)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("首都: %s，人口: %f，面积: %f", info.Capital, info.Population, info.Area)
		return nil
	}

	err = client.Chat(ctx, req, respFunc)
	if err != nil {
		log.Fatal(err)
	}
}
```

通过指定`ChatRequest`请求的```Format:   []byte(`"json"`),``` 参数，可以让模型返回结构化
的数据，然后通过`json.Unmarshal`解析返回的数据。

运行 `go run structured_output/main.go` 可以得到如下输出：

```plaintext
{"capital": "Washington, D.C.", "population": 3.672e6, "area": 7.058e6}
首都: Washington, D.C.，人口: 3672000.000000，面积: 7058000.000000
```

---

## 16. 16_handy-ollama_C5_1._20Ollama_20_20LangChain_20_20-_20Python_20_

原始文件：handy_ollama/16_handy-ollama_C5_1._20Ollama_20_20LangChain_20_20-_20Python_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C5/1.%20Ollama%20在%20LangChain%20中的使用%20-%20Python%20集成.md -->
<!-- 导入时间：2026-06-11 14:46:53 -->

# Ollama 在 LangChain 中的使用 - Python 集成

## 简介

本文档介绍了如何在 Python 环境中使用 Ollama 与 LangChain 集成，以创建强大的 AI 应用。Ollama 是一个开源的大语言模型部署工具，而 LangChain 则是一个用于构建基于语言模型的应用的框架。通过结合这两者，我们可以在本地环境中快速部署和使用先进的AI模型。

> 注: 本文档包含核心代码片段和详细解释。完整代码可在 [Jupyter notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C5/ollama_langchain_python.ipynb) 中找到。

## 1. 环境设置

### 配置 Conda 环境

首先，我们需要在 Jupyter 中使用 Conda 环境。在命令行中执行以下命令：

```bash
conda create -n handlm python=3.10 -y
conda activate handlm
pip install jupyter
python -m ipykernel install --user --name=handlm
```

执行完毕后，重启 Jupyter，并选择该环境的 Kernel，如图所示：

![Jupyter Kernel 选择](../images/C5-1-1.png)

### ⚠️ 注意
> **注意：** 也可以不使用conda虚拟环境，直接使用全局环境。

### 安装依赖

在开始之前，我们需要安装以下包：

- `langchain-ollama`: 用于集成 Ollama 模型到 LangChain 框架中
- `langchain`: LangChain 的核心库，提供了构建 AI 应用的工具和抽象
- `langchain-community`: 包含了社区贡献的各种集成和工具
- `Pillow`: 用于图像处理，在多模态任务中会用到
- `faiss-cpu`: 用于构建简单 RAG 检索器

可以通过以下命令安装：

```bash
pip install langchain-ollama langchain langchain-community Pillow faiss-cpu
```

## 2. 下载所需模型并初始化 OllamaLLM

### 下载 llama3.1 模型

1. 进入官网 [https://ollama.com/download](https://ollama.com/download) 下载并安装 Ollama 到可用的受支持平台。
2. 查看 [https://ollama.ai/library](https://ollama.ai/library) 了解所有可用的模型。
3. 通过 `ollama pull <name-of-model>` 命令获取可用 LLM 模型（例如：`ollama pull llama3.1`）。

命令行执行完毕后如图所示：

![Ollama 模型下载](../images/C5-1-2.png)

模型存储位置：
- Mac: `~/.ollama/models/`
- Linux（或 WSL）: `/usr/share/ollama/.ollama/models`
- Windows: `C:\Users\Administrator\.ollama\models`


## 3. 基本使用示例

### 使用 ChatPromptTemplate 进行对话

ChatPromptTemplate 允许我们创建一个可重用的模板，其中包含一个或多个参数。这些参数可以在运行时动态替换，以生成不同的提示。

```python
template = """
你是一个乐于助人的AI，擅长于解决回答各种问题。
问题：{question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model
chain.invoke({"question": "你比GPT4厉害吗？"})
```

在创建链部分，使用管道操作符 `|`，它将 prompt 和 model 连接起来，形成一个处理流程。这种链式操作使得我们可以轻松地组合和重用不同的组件。

`invoke` 方法触发整个处理链，将我们的问题传入模板，然后将格式化后的提示发送给模型进行处理。

### 流式输出

流式输出是一种在生成长文本时逐步返回结果的技术。这种方法有几个重要的优势：

1. 提高用户体验：用户可以立即看到部分结果，而不是等待整个响应完成。
2. 减少等待时间：对于长回答，用户可以在完整回答生成之前就开始阅读。
3. 实时交互：允许在生成过程中进行干预或终止。

在实际应用中，特别是在聊天机器人或实时对话系统中，流式输出几乎是必不可少的。

```python
from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.1", temperature=0.7)

messages = [
    ("human", "你好呀"),
]

for chunk in model.stream(messages):
    print(chunk.content, end='', flush=True)
```

`model.stream()` 方法是对 Ollama API 的流式输出接口的封装，它返回一个生成器（generator）对象。当调用 `model.stream(messages)` 时，会完成以下操作：

- 向 Ollama API 发送请求，开始生成响应。
- API 开始生成文本，但不是等到全部生成完毕才返回，而是一小块一小块地返回。
- 每收到一小块文本，`stream()` 方法就会 yield 这个文本块。
- `flush=True` 确保每个片段立即显示，而不是等待缓冲区填满。

### 工具调用

工具调用是 AI 模型与外部函数或 API 交互的能力。这使得模型可以执行复杂的任务，如数学计算、数据查询或外部服务调用。

```python
def simple_calculator(operation: str, x: float, y: float) -> float:
    '''实际的代码处理逻辑'''

llm = ChatOllama(
    model="llama3.1",
    temperature=0,
).bind_tools([simple_calculator])

result = llm.invoke("你知道一千万乘二是多少吗？")
```

`bind_tools` 方法允许我们将自定义函数注册到模型中。这样，当模型遇到需要计算的问题时，它可以调用这个函数来获得准确的结果，而不是依赖于其预训练知识。

这种能力在构建复杂的 AI 应用时非常有用，例如：

- 创建可以访问实时数据的聊天机器人
- 构建能执行特定任务（如预订、查询等）的智能助手
- 开发能进行精确计算或复杂操作的 AI 系统

### 多模态模型

Ollama 支持多模态模型，如 bakllava 和 llava。多模态模型是能够处理多种类型输入（如文本、图像、音频等）的 AI 模型。这些模型在理解和生成跨模态内容方面表现出色，使得更复杂和自然的人机交互成为可能。

首先，需要下载多模态模型。在命令行执行：

```bash
ollama pull llava
```

![多模态模型下载](../images/C5-1-3.png)

然后，我们可以使用以下代码来处理图像和文本输入：

```python
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llava", temperature=0)

def prompt_func(data):
    '''构造多模态输入'''

chain = prompt_func | llm | StrOutputParser()

query_chain = chain.invoke(
    {"text": "这个图片里是什么动物啊?", "image": image_b64}
)
```

这里的关键点是：

1. 图像预处理：我们需要将图像转换为 base64 编码的字符串。
2. 提示函数：`prompt_func` 创建了一个包含文本和图像的多模态输入。
3. 链式处理：我们使用 `|` 操作符将提示函数、模型和输出解析器连接起来。

多模态模型在很多场景下都很有用，比如：

- 图像描述生成
- 视觉问答系统
- 基于图像的内容分析和推荐

## 4. 进阶用法

### 使用 ConversationChain 进行对话

`ConversationChain` 是 LangChain 提供的一个强大工具，用于管理多轮对话。它结合了语言模型、提示模板和内存组件，使得创建具有上下文感知能力的对话系统变得简单。

```python
memory = ConversationBufferMemory()

conversation = ConversationChain(
    llm=model,
    memory=memory,
    verbose=True
)

# 进行对话
response = conversation.predict(input="你好，我想了解一下人工智能。")
print("AI:", response)

response = conversation.predict(input="能给我举个AI在日常生活中的应用例子吗？")
print("AI:", response)

response = conversation.predict(input="这听起来很有趣。AI在医疗领域有什么应用？")
print("AI:", response)
```

这里的关键组件是：

1. `ConversationBufferMemory`：这是一个简单的内存组件，它存储所有先前的对话历史。
2. `ConversationChain`：它将语言模型、内存和一个默认的对话提示模板组合在一起。

维护对话历史很重要，因为它允许模型：

- 理解上下文和之前提到的信息
- 生成更连贯和相关的回复
- 处理复杂的多轮对话场景

在实际应用中，你可能需要考虑使用更高级的内存组件，如 `ConversationSummaryMemory`，以处理长对话并避免超出模型的上下文长度限制。

### 自定义提示模板

设计好的提示模板是创建高效 AI 应用的关键。在这个例子中，我们创建了一个用于生成产品描述的复杂提示：

```python
system_message = SystemMessage(content="""
你是一位经验丰富的电商文案撰写专家。你的任务是根据给定的产品信息创作吸引人的商品描述。
请确保你的描述简洁、有力，并且突出产品的核心优势。
""")

human_message_template = """
请为以下产品创作一段吸引人的商品描述：
产品类型: {product_type}
核心特性: {key_feature}
目标受众: {target_audience}
价格区间: {price_range}
品牌定位: {brand_positioning}

请提供以下三种不同风格的描述，每种大约50字：
1. 理性分析型
2. 情感诉求型
3. 故事化营销型
"""

# 示例使用
product_info = {
    "product_type": "智能手表",
    "key_feature": "心率监测和睡眠分析",
    "target_audience": "注重健康的年轻专业人士",
    "price_range": "中高端",
    "brand_positioning": "科技与健康的完美结合"
}
```

这个结构有几个重要的设计考虑：

1. system_prompt：定义了 AI 的角色和总体任务，设置了整个对话的基调。
2. human_message_template：提供了具体的指令和所需信息的结构。
3. 多参数设计：允许灵活地适应不同的产品和需求。
4. 多样化输出要求：通过要求不同风格的描述，鼓励模型展示其多样性。

设计有效的提示模板时，考虑以下几点：

- 明确定义 AI 的角色和任务
- 提供清晰、结构化的输入格式
- 包含具体的输出要求和格式指导
- 考虑如何最大化模型的能力和创造力

### 构建一个简单的 RAG 问答系统

RAG（Retrieval-Augmented Generation）是一种结合了检索和生成的 AI 技术，它通过检索相关信息来增强语言模型的回答能力。RAG 系统的工作流程通常包括以下步骤：

1. 将知识库文档分割成小块并创建向量索引
2. 对用户的问题进行向量化，在索引中检索相关文档
3. 将检索到的相关文档和原始问题一起作为上下文提供给语言模型
4. 语言模型根据检索到的信息生成回答

RAG 的优势在于它可以帮助语言模型访问最新和专业的信息，减少幻觉，并提高回答的准确性和相关性。

LangChain 提供了多种组件，可以与 Ollama 模型无缝集成。这里我们将展示如何将 Ollama 模型与向量存储和检索器结合使用，创建一个简单的 RAG 问答系统。

首先需要确保下载 embedding 模型，可以在命令行执行以下命令：

```bash
ollama pull nomic-embed-text
```

然后，我们可以构建 RAG 系统：

```python
# 初始化 Ollama 模型和嵌入
llm = ChatOllama(model="llama3.1")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 准备文档
text = """
Datawhale 是一个专注于数据科学与 AI 领域的开源组织，汇集了众多领域院校和知名企业的优秀学习者，聚合了一群有开源精神和探索精神的团队成员。
Datawhale 以" for the learner，和学习者一起成长"为愿景，鼓励真实地展现自我、开放包容、互信互助、敢于试错和勇于担当。
同时 Datawhale 用开源的理念去探索开源内容、开源学习和开源方案，赋能人才培养，助力人才成长，建立起人与人，人与知识，人与企业和人与未来的联结。
如果你想在Datawhale开源社区发起一个开源项目，请详细阅读Datawhale开源项目指南[https://github.com/datawhalechina/DOPMC/blob/main/GUIDE.md]
"""

# 分割文本
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = text_splitter.split_text(text)

# 创建向量存储
vectorstore = FAISS.from_texts(chunks, embeddings)
retriever = vectorstore.as_retriever()

# 创建提示模板
template = """只能使用下列内容回答问题:
{context}

Question: {question}
"""
prompt = ChatPromptTemplate.from_template(template)

# 创建检索-问答链
chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
)

# 使用链回答问题
question = "我想为datawhale贡献该怎么做？"
response = chain.invoke(question)
```

这个 RAG 系统的工作原理如下：

1. 文本分割：使用 `RecursiveCharacterTextSplitter` 将长文本分割成小块。
2. 向量化和索引：使用 `OllamaEmbeddings` 将文本块转换为向量，并用 FAISS 创建向量索引。
3. 检索：当收到问题时，系统会将问题向量化，并在 FAISS 索引中检索最相关的文本块。
4. 生成回答：将检索到的相关文本块与原始问题一起提供给语言模型，生成最终答案。

RAG 系统在许多真实场景中非常有用，例如：

- 客户服务：可以基于公司的知识库快速回答客户询问。
- 研究辅助：帮助研究人员快速找到相关文献并总结关键信息。
- 个人助手：结合个人笔记和网络信息，提供个性化的信息检索和建议。

## 结论

通过这些示例，我们展示了如何使用 Ollama 和 LangChain 构建各种 AI 应用，从简单的对话系统到复杂的 RAG 问答系统。这些工具和技术为开发强大的 AI 应用提供了坚实的基础。

Ollama 和 LangChain 的结合为开发者提供了极大的灵活性和可能性。你可以根据具体需求，选择合适的模型和组件，构建出适合你的应用场景的 AI 系统。

随着技术的不断发展，我们期待看到更多创新的应用出现。希望这个指南能够帮助你开始你的 AI 开发之旅，并激发你的创造力，去探索 AI 技术的无限可能。

---

## 17. 17_handy-ollama_C5_2._20Ollama_20_20LangChain_20_20-_20JavaScript_20_

原始文件：handy_ollama/17_handy-ollama_C5_2._20Ollama_20_20LangChain_20_20-_20JavaScript_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C5/2.%20Ollama%20在%20LangChain%20中的使用%20-%20JavaScript%20集成.md -->
<!-- 导入时间：2026-06-11 14:46:53 -->

# Ollama 在 LangChain 中的使用 - JavaScript 集成

## 简介

本文档介绍了如何在 JavaScript 环境中使用 Ollama 与 LangChain 集成，以创建强大的 AI 应用。Ollama 是一个开源的大语言模型部署工具，而 LangChain 则是一个用于构建基于语言模型的应用的框架。通过结合这两者，我们可以在本地环境中快速部署和使用先进的 AI 模型。

> 注: 本文档包含核心代码片段和详细解释。完整代码可在 notebook/c5/ollama_langchain_javascript 中找到。

## 1. 环境设置

### 配置Node.js环境

首先，确保你的系统已安装 Node.js。你可以从 [Node.js官网](https://nodejs.org/) 下载并安装最新版本。

### 创建项目并安装依赖

1. 切换到运行目录运行：

```bash
cd notebook/C5/ollama_langchain_javascript
npm init -y
```

2. 安装必要的依赖：

```bash
npm install @langchain/ollama @langchain/core @langchain/community zod
```

3. 在 `package.json` 文件中添加 `"type": "module"` 以启用ES模块支持：

```json
{
  "type": "module",
  // ... 其他配置
}
```

## 2. 下载所需模型并初始化 Ollama
### 下载 llama3.1 模型

1. 进入官网 [https://ollama.com/download](https://ollama.com/download) 下载并安装 Ollama 到可用的受支持平台。
2. 查看 [https://ollama.ai/library](https://ollama.ai/library) 了解所有可用的模型。
3. 通过 `ollama pull <name-of-model>` 命令获取可用 LLM 模型（例如：`ollama pull llama3.1`）。

命令行执行完毕后如图所示：

![Ollama 模型下载](../images/C5-1-2.png)

模型存储位置：
- Mac: `~/.ollama/models/`
- Linux（或 WSL）: `/usr/share/ollama/.ollama/models`
- Windows: `C:\Users\Administrator\.ollama\models`

下载完毕后，需要确保 Ollama 服务已经启动：

```bash
ollama ps
```
![img.png](../images/C5-2-1.png)


## 3. 基本使用示例

### 使用 ChatOllama 进行简单对话

可运行 `base_chat.js` 文件，具体代码如下：

```javascript
import { Ollama } from "@langchain/community/llms/ollama";

const ollama = new Ollama({
  baseUrl: "http://localhost:11434",  // 确保Ollama服务已经启动
  model: "llama3.1", // 替换为实际使用的模型
});

const stream = await ollama.stream(
  `你比GPT4厉害吗?`
);

const chunks = [];
for await (const chunk of stream) {
  chunks.push(chunk);
}

console.log(chunks.join(""));
```

运行代码：

```bash
node base_chat.js
```

这段代码做了以下几件事：

1. 导入 Ollama 类并初始化它，指定模型和基础URL。
2. 使用 `stream` 方法发送一个问题给模型，这允许我们逐块接收响应。
3. 使用 for-await 循环收集所有响应块。
4. 将所有块组合并打印出完整响应。

### 多模态模型使用

运行`base_multimodal.js`文件，具体代码如下：

```javascript
import { Ollama } from "@langchain/community/llms/ollama";
import * as fs from "node:fs/promises";

const imageData = await fs.readFile("../../../docs/images/C5-1-4.png"); // 可以替换为你想询问的图片
const model = new Ollama({
  model: "llava",
  baseUrl: "http://127.0.0.1:11434",
}).bind({
  images: [imageData.toString("base64")],
});
const res = await model.invoke("图片里是什么动物呀？");

console.log({ res });
```

运行代码：

```bash
node base_multimodal.js
```

这段代码演示了如何使用多模态模型（如 llava）处理图像和文本输入：

1. 读取图像文件并将其转换为base64编码。
2. 初始化 Ollama 模型，并使用 `bind` 方法将图像数据绑定到模型。
3. 使用 `invoke` 方法发送一个关于图像的问题。
4. 打印模型的响应。

### 工具调用

运行 `base_tool.js` 文件，代码如下：

```javascript
import { tool } from "@langchain/core/tools";
import { ChatOllama } from "@langchain/ollama";
import { z } from "zod";

// 定义简单计算器工具
const simpleCalculatorTool = tool((args) => {
  const { operation, x, y } = args;
  switch (operation) {
    case "add":
      return x + y;
    case "subtract":
      return x - y;
    case "multiply":
      return x * y;
    case "divide":
      if (y !== 0) {
        return x / y;
      } else {
        throw new Error("Cannot divide by zero");
      }
    default:
      throw new Error("Invalid operation");
  }
}, {
  name: "simple_calculator",
  description: "Perform simple arithmetic operations",
  schema: z.object({
    operation: z.enum(["add", "subtract", "multiply", "divide"]),
    x: z.number(),
    y: z.number(),
  }),
});

// 定义模型
const llm = new ChatOllama({
  model: "llama3.1",
  temperature: 0,
});

// 将工具绑定到模型
const llmWithTools = llm.bindTools([simpleCalculatorTool]);

// 使用模型进行工具调用
const result = await llmWithTools.invoke(
  "你知道一千万乘二是多少吗？请使用 'simple_calculator' 工具来计算。"
);

console.log(result);
```

运行代码：

```bash
node base_tool.js
```

这段代码展示了如何定义和使用工具：

1. 使用 `tool` 函数定义一个简单的计算器工具，包括操作逻辑和参数schema。
2. 初始化 ChatOllama 模型。
3. 使用 `bindTools` 方法将工具绑定到模型。
4. 使用 `invoke` 方法发送一个需要计算的问题，模型会自动调用相应的工具。

## 4. 进阶用法

### 自定义提示模板

自定义提示模板不仅提高了内容生成的效率，还确保了输出的一致性和针对性。通过精心设计的模板，我们可以充分利用AI模型的能力，同时保持对输出内容的控制和指导：

```javascript
import { ChatOllama } from "@langchain/ollama";
import { ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate } from "@langchain/core/prompts";

// 初始化ChatOllama模型
const model = new ChatOllama({
  model: "llama3.1",
  temperature: 0.7,
});

const systemMessageContent = `
你是一位经验丰富的电商文案撰写专家。你的任务是根据给定的产品信息创作吸引人的商品描述。
请确保你的描述简洁、有力，并且突出产品的核心优势。
`;

const humanMessageTemplate = `
请为以下产品创作一段吸引人的商品描述：
产品类型: {product_type}
核心特性: {key_feature}
目标受众: {target_audience}
价格区间: {price_range}
品牌定位: {brand_positioning}

请提供以下三种不同风格的描述，每种大约50字：
1. 理性分析型
2. 情感诉求型
3. 故事化营销型
`;

const prompt = ChatPromptTemplate.fromMessages([
  SystemMessagePromptTemplate.fromTemplate(systemMessageContent),
  HumanMessagePromptTemplate.fromTemplate(humanMessageTemplate),
]);

const chain = prompt.pipe(model);

async function generateProductDescriptions(productInfo) {
  const response = await chain.invoke(productInfo);
  return response.content;
}

// 示例使用
const productInfo = {
  product_type: "智能手表",
  key_feature: "心率监测和睡眠分析",
  target_audience: "注重健康的年轻专业人士",
  price_range: "中高端",
  brand_positioning: "科技与健康的完美结合"
};

generateProductDescriptions(productInfo)
  .then((result) => console.log(result))
  .catch((error) => console.error("Error:", error));
```

运行代码：

```bash
node advanced_prompt.js
```

这段代码展示了如何创建和使用自定义提示模板：

1. 定义系统消息和人类消息模板。
2. 使用 `ChatPromptTemplate.fromMessages` 创建一个完整的提示模板。
3. 使用 `pipe` 方法将提示模板与模型连接起来，创建一个处理链。
4. 定义一个函数来生成产品描述，该函数使用处理链来处理输入的产品信息。

自定义提示模板在实际应用中有着广泛的用途，尤其是在需要生成特定格式或风格的内容时。以下是一些实际应用场景：
1. 电子商务产品描述生成：正如本例所示，可以用于自动生成不同风格的产品描述，提高产品页面的吸引力和转化率。

2. 客户服务回复模板：可以创建各种情景的回复模板，如处理投诉、提供产品信息等，确保客服回复的一致性和专业性。

3. 新闻报道生成：可以设计模板来生成不同类型的新闻报道，如突发新闻、深度分析等，帮助记者快速起草初稿。

4. 个性化营销邮件：根据客户数据和营销目标，生成个性化的营销邮件内容，提高邮件营销的效果。

### 高级JSON输出与知识图谱生成

在这个例子中，我们展示了如何使用 Ollama 和 LangChain 生成结构化的 JSON 输出，特别是用于创建知识图谱。
这种方法与 Microsoft 的开源项目 GraphRAG 有着密切的联系，尤其是在自动化知识提取和三元组生成方面。

```javascript
import { ChatOllama } from "@langchain/ollama";
import { PromptTemplate } from "@langchain/core/prompts";
import { HumanMessage, SystemMessage } from "@langchain/core/messages";

const systemTemplate = `
你是一位医疗领域的专家，擅长创建知识图谱。请将所有响应格式化为具有以下结构的JSON对象：
{
  "节点": [
    {"id": "string", "标签": "string", "类型": "string"}
  ],
  "关系": [
    {"源": "string", "目标": "string", "关系": "string"}
  ]
}
确保所有节点id都是唯一的，并且关系引用的是已存在的节点id。
`;

const humanTemplate = `
请为医疗主题"{topic}"创建一个知识图谱。包括以下相关概念: {concepts}。
提供至少5个节点和5个关系。请确保使用中文回答。
`;

const systemMessage = new SystemMessage(systemTemplate);

const humanPrompt = PromptTemplate.fromTemplate(humanTemplate);

const llmJsonMode = new ChatOllama({
  baseUrl: "http://localhost:11434", // 默认值
  model: "llama3.1",
  format: "json",
});

async function generateMedicalKnowledgeGraph(topic, concepts) {
  try {
    const humanMessageContent = await humanPrompt.format({
      topic: topic,
      concepts: concepts.join("、"),
    });

    const humanMessage = new HumanMessage(humanMessageContent);

    const messages = [systemMessage, humanMessage];

    const result = await llmJsonMode.call(messages);
    console.log(JSON.stringify(result, null, 2));
    return result;
  } catch (error) {
    console.error("生成知识图谱时出错:", error);
  }
}

// 使用示例
const topic = "糖尿病";
const concepts = ["胰岛素", "血糖", "并发症", "饮食管理", "运动疗法"];

generateMedicalKnowledgeGraph(topic, concepts);
```

运行代码：

```bash
node advanced_json.js
```

这段代码演示了如何使用 Ollama 生成结构化的 JSON 输出：

1. 定义系统模板，指定期望的 JSON 结构。
2. 创建一个人类提示模板，用于生成知识图谱的请求。
3. 初始化 ChatOllama 模型，设置 `format: "json"` 以获取JSON输出。
4. 定义一个函数来生成医疗知识图谱，该函数组合系统消息和人类消息，并调用模型。

我们可以窥见到通过 json 格式的特定输出，可以将其运用到许多方面：

1. **自动化三元组生成**：
   在传统方法中，创建知识图谱通常需要大量的人工标注工作。专家需要仔细阅读文档，识别重要概念和它们之间的关系，然后手动创建三元组（主体-关系-客体）。这个过程不仅耗时，而且容易出错，特别是在处理大量文档时。
   使用我们的方法，大语言模型可以自动从给定的主题和概念生成相关的节点和关系。这极大地加速了知识图谱的构建过程。


2. **数据增强**：
   这种方法不仅可以用于直接生成知识图谱，还可以用于数据增强。例如：
   - 扩展现有的训练数据集：通过让模型基于已有的三元组生成新的相关三元组。
   - 创建多样化的示例：为不同的医疗条件生成知识图谱，增加数据的多样性。
   - 跨语言数据生成：通过调整提示，可以生成不同语言的知识图谱，支持多语言应用。


3. **提高数据质量**：
   大语言模型可以利用其广泛的知识基础，生成高质量、连贯的知识图谱。通过精心设计的提示，我们可以确保生成的数据符合特定的质量标准和领域规范。


4. **灵活性和可扩展性**：
   这种方法非常灵活，可以轻松适应不同的领域和需求：
   - 通过修改系统提示，我们可以改变输出的JSON结构，以适应不同的知识图谱格式。
   - 可以轻松地将此方法扩展到其他领域，如科技、金融、教育等。



## 结论

通过这些示例，我们展示了如何使用 Ollama 和 LangChain 在 JavaScript 环境中构建各种 AI 应用，从简单的对话系统到复杂的知识图谱生成。这些工具和技术为开发强大的AI应用提供了坚实的基础。

Ollama 和 LangChain 的结合为开发者提供了极大的灵活性和可能性。你可以根据具体需求，选择合适的模型和组件，构建出适合你的应用场景的 AI 系统。

随着技术的不断发展，我们期待看到更多创新的应用出现。希望这个指南能够帮助你开始你的 AI 开发之旅，并激发你的创造力，去探索 AI 技术的无限可能。

---

## 18. 18_handy-ollama_C6_1._20_20FastAPI_20_20Ollama_20_

原始文件：handy_ollama/18_handy-ollama_C6_1._20_20FastAPI_20_20Ollama_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C6/1.%20使用%20FastAPI%20部署%20Ollama%20可视化对话界面.md -->
<!-- 导入时间：2026-06-11 14:46:54 -->

# FastAPI 部署 Ollama 可视化对话界面

## 一、目录结构

仓库 notebook 的 C6 文件夹下：


    fastapi_chat_app/
    │
    ├── app.py
    ├── websocket_handler.py
    ├── static/
    │   └── index.html
    └── requirements.txt


- `app.py`  FastAPI 应用程序的主要设置和路由。
- `websocket_handler.py` 处理 WebSocket 连接和消息流。
- `static/index.html` HTML页面。
- `requirements.txt` 所需依赖，通过 pip install -r requirements.txt 安装。

## 二、克隆本仓库

```bash
git clone https://github.com/AXYZdong/handy-ollama
```

## 三、安装依赖

```bash
pip install -r requirements.txt
```

## 四、核心代码

`app.py` 文件中的核心代码如下：

```python
import ollama
from fastapi import WebSocket

async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()  # 接受WebSocket连接
    user_input = await websocket.receive_text()  # 接收用户输入的文本消息

    stream = ollama.chat(  # 使用ollama库与指定模型进行对话
        model='llama3.1',  # 指定使用的模型为llama3.1
        messages=[{'role': 'user', 'content': user_input}],  # 传入用户的输入消息
        stream=True  # 启用流式传输
    )

    try:
        for chunk in stream:  # 遍历流式传输的结果
            model_output = chunk['message']['content']  # 获取模型输出的内容
            await websocket.send_text(model_output)  # 通过WebSocket发送模型输出的内容
    except Exception as e:  # 捕获异常
        await websocket.send_text(f"Error: {e}")  # 通过WebSocket发送错误信息
    finally:
        await websocket.close()  # 关闭WebSocket连接
```

**接受 WebSocket 连接：**
- `await websocket.accept()`：首先，函数接受来自客户端的 WebSocket 连接请求，建立与客户端的通信通道。

**接收用户输入：**
- `user_input = await websocket.receive_text()`：通过 WebSocket 从客户端接收一条文本消息，获取用户输入的内容。

**初始化对话流：**
- `stream = ollama.chat(...)`：调用 ollama 库中的 chat 方法，指定使用的模型为 llama3.1。将用户的输入作为消息传递给模型，并启用流式传输（stream=True），以便逐步获取模型生成的回复。

**处理模型输出：**
- `for chunk in stream`：遍历从模型中流式传输过来的数据块。
- `model_output = chunk['message']['content']`：从每个数据块中提取出模型生成的文本内容。
- `await websocket.send_text(model_output)`：通过 WebSocket 将提取出的模型回复发送回客户端，实现实时对话。

**异常处理：**
- `except Exception as e`：如果在处理过程中出现任何异常（例如，网络问题、模型错误等），捕获异常并通过 WebSocket 发送一条错误信息，告知客户端发生了错误。 

**关闭 WebSocket 连接：**
- `finally`：无论是否发生异常，最终都确保关闭 WebSocket 连接，以释放资源并结束会话。

## 五、运行app

1. 在目录下 (`fastapi_chat_app/`)；
2. 运行 app.py 文件。

```bash
uvicorn app:app --reload
```

打开页面。

![](../images/C6-1-1.png)

后台显示的正常输出。

![](../images/C6-1-2.png)

---

## 19. 19_handy-ollama_C6_2._20_20WebUI_20_20Ollama_20_

原始文件：handy_ollama/19_handy-ollama_C6_2._20_20WebUI_20_20Ollama_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C6/2.%20使用%20WebUI%20部署%20Ollama%20可视化对话界面.md -->
<!-- 导入时间：2026-06-11 14:46:54 -->

# WebUI 部署 Ollama 可视化对话界面

参考仓库地址：https://github.com/ollama-webui/ollama-webui-lite

## 一、使用 Node.js 部署
### 1. 安装 Node.js

下载并安装 `Node.js` 工具：https://www.nodejs.com.cn/download.html

![](../images/C6-2-1.png)

设置镜像源，例如使用如下的镜像源。

```bash
npm config set registry http://mirrors.cloud.tencent.com/npm/
```

### 2. 克隆 ollama-webui 仓库

在终端中克隆 ollama-webui 仓库，切换 ollama-webui 代码的目录。

```bash
git clone https://github.com/ollama-webui/ollama-webui-lite.git
cd ollama-webui-lite
```

### 3. 安装依赖

在终端中安装依赖。

```bash
npm ci
```

![](../images/C6-2-2.png)

### 4. 运行

```bash
npm run dev
```

![](../images/C6-2-3.png)

点击 `http://localhost:3000/` ，打开页面。

![](../images/C6-2-4.png)


## 二、使用 Docker 部署

本小节在 Windows 下使用 Docker 部署 open-webui 。

参考教程 [Ollama 在 Windows 下的安装与配置](../C2/2.%20Ollama%20在%20Windows%20下的安装与配置.md)，提前安装 Ollama。在终端使用以下命令，拉取 `ghcr.io/open-webui/open-webui:main` 镜像并运行。

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

命令终端出现以下结果，表示运行成功。

![](../images/C6-2-5.png)

命令运行成功后，在 Docker 的 Container 下会出现 `open-webui`，如下图所示。

![](../images/C6-2-6.png)

之后点击端口访问，如下图所示。也可以直接在浏览器输入 `http://localhost:3000/` 访问。

![](../images/C6-2-7.png)

打开后会出现登录到 Open WebUI，只需注册一下账号即可。

![](../images/C6-2-8.png)

![](../images/C6-2-9.png)

选择模型之后，就可以开始对话了。

![](../images/C6-2-10.png)

以下是使用 `qwen2:1.5b` 对话的一个示例。

![](../images/C6-2-11.png)

如果想探索更多功能可参考：https://github.com/open-webui/open-webui

---

## 20. 20_handy-ollama_C7_1._20_20AI_20Copilot_20_

原始文件：handy_ollama/20_handy-ollama_C7_1._20_20AI_20Copilot_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/1.%20搭建本地的%20AI%20Copilot%20编程助手.md -->
<!-- 导入时间：2026-06-11 14:46:55 -->

# 搭建本地的 AI Copilot 编程助手

## 简介

本文档介绍了如何在本地搭建类似 Copilot 的编程助手，以帮助您写出更加优美，效率的代码。

从过本课程你将学会，使用 Ollama 集成本地编程助手，其中包括

- Continue
- Aider

> 注意：
>
> 1. 我们讲主要讲解 VScode 的安装和基本使用方式。jetbrain 使用方式和 VScode 大同小异，参考 vscode 即可。
> 2.  jetbrain 可以使用的功能和可配置项不如 VScode 丰富，建议使用 VScode
> 3. 本地搭建 Copilot 对机器要求较高，特别是代码自动补全部分，若无特殊需求，建议购买 API 使用。

## 一、AI 编程介绍

### 1.1 为什么我们要使用 AI 编程？

大语言模型问世已久，但是其表现最出色的领域一直是编程领域，原因如下：

1. **明确的对错标准。** 在编程世界里, 代码要么能跑, 要么不能。这种非黑即白的特性让 AI 更容易判断自己的输出质量。
2. **精确的语言。** 编程语言没有太多模棱两可的地方。每个符号、每个关键字都有明确的含义。这种精确性正是 AI 模型所擅长的。
3. **目标明确的任务。** 写代码时, 我们通常有明确的目标。比如, "写一个计算斐波那契数列的函数"。这种清晰的指令让 AI 更容易集中精力解决问题。
4. **知识的通用性。** 学会了一种编程语言的基本概念, 很多东西都能迁移到其他语言。这种知识的可迁移性让 AI 模型在编程领域学习效率特别高。

### 1.2 我们如何使用 AI 编程？

1. 使用大模型对话应用（这里不再讲解）
2. 使用集成开发环境（IDE）
   - Continue
3. 使用命令行工具
   - Aider

## 二、集成开发环境 Continue 接入

### 2.1 安装所需模型

1. 安装 Ollama
2. 安装以下模型
   - 安装通用问答模型 `ollama pull llama3:8b`
   - 安装自动代码补全模型: `ollama pull starcoder2:3b`
   - 安装 embedding 模型: `ollama pull nomic-embed-text`

### 2.2 在 VScode 安装 Continue 以及配置本地 Ollama 

1. 在 VScode 插件库安装模型

   搜索 Continue ，看到如下的图标，点击 install 或者安装

   ![image-20240819182555379](../images/C7-1-1.png)

2. （推荐操作）强烈建议将"继续"移至 VS Code 的右侧边栏。这有助于在使用"继续"时保持文件资源管理器打开，并且可以使用简单的键盘快捷键切换侧边栏。

   ![move-to-right-sidebar](../images/C7-1-2.png)

3. 配置 Ollama

   方式1：点击 Select model----选择 Add model----点击 Ollama----选择 Autodetect

   这样，就可以自动选择刚刚我们在 Ollama 上下载好的模型进行代码推理工具了。

   ![image-20240820155729323](../images/C7-1-3.png)

   ![1724140799734](../images/C7-1-4.png)

   方式2：点击如图所示的设置按钮，进入配置页面，粘贴如下配置

   ``` typescript
   {
     "models": [
       {
         "title": "Ollama",
         "provider": "ollama",
         "model": "AUTODETECT"
       }
     ],
     "tabAutocompleteModel": {
       "title": "Starcoder 2 3b",
       "provider": "ollama",
       "model": "starcoder2:3b"
     },
     "embeddingsProvider": {
       "provider": "ollama",
       "model": "nomic-embed-text"
     }
   }
   ```

   ![1724140913191](../images/C7-1-5.png)

### 2.3 基本使用指南

1. **轻松理解代码**

![](../images/C7-1-6.png)

- VS Code : `cmd+L` ( MacOS ) / `ctrl+L` ( Windows )
- JetBrains : `cmd+J` ( MacOS ) / `ctrl+J` ( Windows )

2. **使用 Tab 键自动完成代码**

![20240821110151_rec_](../images/C7-1-7.png)

- VS Code : `tab` ( MacOS ) / `tab` ( Windows )
- JetBrains : `tab` ( MacOS ) / `tab` ( Windows )

3. **AI快速修改你的代码**

![](../images/C7-1-8.png)

- VS Code : `cmd+I` ( MacOS ) / `ctrl+I` ( Windows )
- JetBrains : `cmd+I` ( MacOS ) / `ctrl+I` ( Windows )

3. **根据当前代码目录提问** 

![](../images/C7-1-9.png)

- VS Code: `@codebase` ( MacOS ) / `@codebase` ( Windows )
- JetBrains : 未来将支持

4. **根据官方文档提问** 

![](../images/C7-1-10.png)

-  VS Code : `@docs` ( MacOS ) / `@docs` ( Windows )
-  JetBrains : `@docs` ( MacOS ) / `@docs` ( Windows )

### 2.4 参考资料

官方网站：https://docs.continue.dev/intro

## 三、命令行环境 Aider 接入

Aider 是基于命令行的编程助手，比起集成开发环境，它拥有顶级的系统权限和功能使用，但同时意味着它更难上手。

以下教程将教会你安装 Aider 以及连接到 Ollama 服务

此外，请确保：

1. 安装了 git 并且有 git 使用经验
2. python 使用经验

### 3.1 安装 Aider

1. Aider 的使用过程中对 python 环境有大量依赖，建议使用 conda 新开一个环境或者使用 python 新建虚拟环境，以下使用 conda 演示

   - 新起一个 conda 虚拟环境（python 虚拟环境同理）

     ``` pyth
     conda create -n aider_env python=3.9
     ```

   - 进入该虚拟环境

     ``` 
     conda activate aider_env
     ```

   - 按照以下命令安装

     ```
     python -m pip install aider-chat
     ```

### 3.2 设置 Ollama 并启动

1. 启动命令行，按照如下设置环境变量

   ``` 
   export OLLAMA_API_BASE=http://127.0.0.1:11434 # Mac/Linux环境
   setx OLLAMA_API_BASE http://127.0.0.1:11434 # Windows环境,设置以后重启shell工具
   ```

2. cd 进入自己本地的代码仓库位置，若没有，Aider 会自动在当前目录下初始化 git 仓库

   ``` 
   #example 
   cd D:\Myfile\handy-ollama\handy-ollama\handy-ollama
   ```

3. 使用以下命令运行 Aider

   ``` powershell
   aider --model ollama/<你的模型名字>
   #example
   #aider --model ollama/llama3:8b
   ```

   你也可以使用 .env 文件配置 Aider 相关信息

   比如

   ``` 
   ## 指定OPENAI_KEY(如果有的话)
   OPENAI_API_KEY=xxx
   
   ## 指定你使用model
   AIDER_MODEL=ollama/llama3:8b
   ```

   更多配置参考：https://aider.chat/docs/config/dotenv.html

4. 进入以下页面即成功

   ![image-20240820123914217](../images/C7-1-11.png)

5. 你现在可以跟他聊天，或者给他发送一些指令，它可以直接修改你的代码

   ![image-20240820125404804](../images/C7-1-12.png)

### 3.3 基本使用

1. 你可以问它一些关于这个仓库的基本信息

   ![image-20240820125715218](../images/C7-1-13.png)

2. Add Files 添加文件

   ``` 
   /add <file1> <file2> ...
   ```

   然后你就可以根据这些文件来做一些提问

   - 你可以在不添加任何文件的情况下使用 Aider，它会根据您的请求尝试找出需要编辑哪些文件。(但是想过往往不好)
   - 添加相关的文件以对某个特定的代码或者文件进行修改或者答疑。（不要添加一堆额外的文件。如果添加太多文件，生成效果也不好，并且需要花费更多 Token ）。 

   示例：

   ![image-20240820130419082](../images/C7-1-14.png)

   ![image-20240820130448133](../images/C7-1-15.png)

   ![image-20240820130508193](../images/C7-1-16.png)

3. 使用 Aider 直接对代码文件或者其他文件进行修改，比如对 Readme最后一行加一个总结

   ![image-20240821140244324](../images/C7-1-17.png)

   查看实际文件

   ![image-20240821140411829](../images/C7-1-18.png)

4. 如果不希望 Aider 对文件进行实际操作，可以在对话前添加操作符 /ask

5. 使用 /drop 删除所有添加入的文件

### 3.4 参考资料

常用斜杠命令列表：

| 命令           | 描述                                                         |
| -------------- | ------------------------------------------------------------ |
| `/add`         | 将文件添加到聊天中，以便 GPT 可以编辑或详细审查它们          |
| `/ask`         | 询问关于代码库的问题，而不编辑任何文件                       |
| `/chat-mode`   | 切换到新的聊天模式                                           |
| `/clear`       | 清除聊天历史                                                 |
| `/clipboard`   | 将剪贴板中的图像/文本添加到聊天中（可选择为图像提供名称）    |
| `/code`        | 请求对代码进行更改                                           |
| `/commit`      | 提交在聊天外对仓库所做的编辑（提交信息可选）                 |
| `/diff`        | 显示自上次消息以来的更改差异                                 |
| `/drop`        | 从聊天会话中移除文件以释放上下文空间                         |
| `/exit`        | 退出应用程序                                                 |
| `/git`         | 运行 git 命令                                                |
| `/help`        | 询问关于 aider 的问题                                        |
| `/lint`        | 对提供的文件或聊天中的文件进行代码检查和修复（如果未提供文件） |
| `/ls`          | 列出所有已知文件，并指示哪些文件包含在聊天会话中             |
| `/map`         | 打印当前仓库信息                                             |
| `/map-refresh` | 强制刷新仓库信息并打印出来                                   |
| `/model`       | 切换到新的语言模型                                           |
| `/models`      | 搜索可用模型列表                                             |
| `/quit`        | 退出应用程序                                                 |
| `/read-only`   | 将文件添加到聊天中，仅供参考，不可编辑                       |
| `/run`         | 运行 shell 命令，并可选择将输出添加到聊天中（别名：!）       |
| `/test`        | 运行 shell 命令，并在非零退出代码时将输出添加到聊天中        |
| `/tokens`      | 报告当前聊天上下文使用的令牌数量                             |
| `/undo`        | 如果最后一次 git 提交是由 aider 完成的，则撤销该提交         |
| `/voice`       | 录制并转录语音输入                                           |
| `/web`         | 抓取网页，转换为 markdown 并添加到聊天中                     |

更多用法请参照 https://aider.chat/docs/usage.html

## 四、集成开发环境 RooCline 接入（新）

### 4.1 Cline 和 RooCline

Cline是目前世界范围内最火热的 vscode 的 ai 编程插件。它对人工智能辅助的运用方式与市场上大多数工具不同。它并非仅仅专注于代码生成或补全，而是作为一种系统级工具运行，能够与整个开发环境进行交互。在处理复杂的调试场景、大规模重构或集成测试时，这一特性就显得尤为重要，具体我们可以看参考资料中的Cline部分。今天我们要介绍的是 Roo Cline。

RooCline 是 Cline 的增强版，专注于提升开发效率和灵活性。它支持多语言、多模型（如 Gemini、Meta 等），并提供了智能通知、文件处理优化、缺失代码检测等功能。此外，RooCline 还支持与 Cline 并行运行，适合需要同时处理多种任务的开发者。

虽然 Roo Cline 的量级仍然不及 Cline，但增速很快。它在 Cline 的基础上，加了一些额外的实验功能，还能自我编写部分代码，只需要人类做少量干预。

并且 Cline 消耗的 Token 数量很高，这或多或少影响了日常开发成本。

![img](../images/C7-1-19)



### 4.2 在 VScode 安装 RooCline 以及配置本地 Ollama

1. Ollama 安装模型（以 deepseek-r1:1.5b 为例）

   ``` cmd
   ollama run deepseek-r1:1.5b
   ```

2. 在 VScode 插件库安装模型

   搜索 Roo Cline ，看到如下的图标，点击 install 或者安装

   ![image-20250219195711913](../images/C7-1-20)

3. 配置 ollama

   1. 点击右边 Roo cline 图标
   2. 点击设置图标
   3. 输入模型名称
   4. 点击 Done 

   ![1739959486185](../images/C7-1-21)

4. 现在，你可以像使用其他任何集成编辑器+ ai 一样使用 vscode

   ![image-20250219183012967](../images/C7-1-22)

接下来，我们会介绍一些 Roo cline 独有的功能！

### 4.3  Roo Cline 特性

注意，这些特性需要依赖一定的大模型能力，特别是在控制系统级别应用的时候。我们举例中的 deepseek-r1:1.5b 不具备以下这些操作的能力，会报错复杂度太高。建议接入 deepseek 的 api 访问（很便宜）。

以下1~2功能点击功能区域的 Prompt 图标即可进入配置页面

![image-20250219191751660](../images/C7-1-23)

1. 支持任意 API/模型

   - OpenRouter/Anthropic/Glama/OpenAI/Google Gemini/AWS Bedrock/Azure/GCP Vertex

   - 本地模型（LM Studio/Ollama）及任何 OpenAI 兼容接口

   - 不同模式可使用不同模型（如架构设计用高级模型，日常编码用经济模型）

   - 会话级使用量追踪（Token 消耗和成本统计）

2. 自定义模式：通过模式定制 Roo Code 的角色、指令和权限：

   - 内置模式
     - **Code** 模式：默认多功能编码助手
     - **Architect** 模式：系统级设计和架构分析
     - **Ask** 模式：深度研究及问题解答

   - 用户创建模式
     - 输入"Create a new mode for <X>"即可生成定制角色
     - 每个模式可拥有独立指令和技能集（在 Prompts 标签管理）

   - 高级功能
     - 文件类型限制（如 ask/architect 模式仅编辑 markdown）
     - 自定义文件规则（如仅操作 .test.ts 测试文件）
     - 模式间切换（如自动转代码模式实现具体功能）
     - 自主创建新模式（含角色定义和文件限制）

3. 颗粒度控制 Roo cline 权限

   点击设置界面进入：可以在 Auto-Approve Setting 控制 Roo cline 的权限.

   注意，这里控制的是哪些操作可以不经过你的同意自动进行。否则将会在进行前对你进行一次点击确认过程

   ![image-20250219192545512](../images/C7-1-24)

4. 文件与编辑器操作

   - 项目文件创建/编辑（显示差异对比）

   - 自动响应代码错误（缺失导入、语法问题等）

   - 通过编辑器时间轴追踪变更（便于审查/回滚）


5. 命令行集成

   - 包管理/构建/测试命令

   - 监控输出并自动适配错误

   - 后台持续运行开发服务器
   支持审批策略：逐条确认/常规操作自动批准


6. 浏览器自动化

   在第三步中，选择以下选项即可让 Roo Cline拥有网页自动化能力

   ![image-20250219193011656](../images/C7-1-25)

   - 启动本地/远程 Web 应用

   - 点击/输入/滚动/截图操作

   - 收集控制台日志调试运行时问题
   适用于端到端测试和视觉验证


7. MCP 工具扩展

   Model Context Protocol (MCP) 是 Roo 的能力扩展协议，允许 Roo 与本地服务器通信，这些服务器提供额外的工具和资源。相当于给这个编程助手装上了"外接大脑"。

   本地/云端双模式：既可以用你电脑本地的工具服务，也能连社区共享的现成模块

   动态创建工具：直接告诉 Roo "做个能查最新 npm 文档的工具"，它会自动生成对接代码

   举例：

   1. 接社区资源：用别人造好的轮子

      比如接入已存在的「天气 API 查询工具」

      直接使用开源社区验证过的工具

   2. 自建私藏工具：根据业务需求定制

      说"做个能抓取公司内部日志的工具"

      Roo 会自动生成：

      ```python
      # 示例自动生成的工具框架
      class LogTool(MCPPlugin):
          def fetch_logs(self, service_name):
          # 自动对接公司日志系统
          # 返回最近1小时的关键错误日志
      ...
      ```

      你审核通过后，这个工具就会出现在 Roo 的技能列表里

   3. 安全机制：所有新增工具需要人工审核授权才会激活，防止随意调用敏感接口

   ![image-20250219192743923](../images/C7-1-26)

8. 上下文@：提供额外上下文的方式：

   - `@file`：嵌入文件内容

   - `@folder`：包含完整目录结构

   - `@problems`：引入工作区错误/警告

   - `@url`：获取 URL 文档（转 markdown）

   - `@git`：提供 Git 提交记录/差异分析
   帮助聚焦关键信息，优化 token 使用


**参考资料（推荐阅读）**

Roo Cline github地址：https://github.com/RooVetGit/Roo-Code 现已改名叫 Roo-Code，更多新功能等你去发现

Cline 介绍：https://zhuanlan.zhihu.com/p/21779725904

Cline 和 Cursor 对比：https://aicoding.csdn.net/679052f1911edf5f3b049d25.html

使用 ai 编程工具从零不写一行代码完成一个AI服务网站：https://cloud.tencent.com/developer/article/2479975

---

## 21. 21_handy-ollama_C7_2._20Dify_20_20Ollama_20_

原始文件：handy_ollama/21_handy-ollama_C7_2._20Dify_20_20Ollama_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/2.%20Dify%20接入%20Ollama%20部署的本地模型.md -->
<!-- 导入时间：2026-06-11 14:46:55 -->

# Dify 接入 Ollama 部署的本地模型

Dify 支持接入 Ollama 部署的大型语言模型推理和 embedding 能力。

## 快速接入


1. 下载 Ollama

   访问 [Ollama 安装与配置](../C2)，查看 Ollama 本地部署教程。

2. 运行 Ollama 并与 Llama 聊天

    ```bash
    ollama run llama3.1
    ```

    启动成功后，ollama 在本地 11434 端口启动了一个 API 服务，可通过 `http://localhost:11434` 访问。

    其他模型可访问 [Ollama Models](https://ollama.ai/library) 了解详情。

3. 在 Dify 中接入 Ollama

   在 `设置 > 模型供应商 > Ollama` 中填入：

   ![](../images/C7-2-1.png)
   ![](../images/C7-2-2.png)
   ![](../images/C7-2-3.png)

   - 模型名称：`llama3.1`
   
   - 基础 URL ：`http://<your-ollama-endpoint-domain>:11434`
   
     此处需填写可访问到的 Ollama 服务地址。
   
     若 Dify 为 docker 部署，建议填写局域网 IP 地址，如：`http://192.168.1.100:11434` 或 docker 宿主机 IP 地址，如：`http://172.17.0.1:11434`。
      > 注：查找局域网 IP 地址命令：
      >  - 在 Linux/macOS 上，使用命令 `ip addr show` 或 `ifconfig`。
      >  - 在 Windows 上，使用 `ipconfig` 命令查找类似的地址。
      >  - 通常，这个地址会在 eth0 或 wlan0 接口下显示，取决于你是使用有线网络还是无线网络。     
   
     若为本地源码部署，可填写 `http://localhost:11434`。

   - 模型类型：`对话`

   - 模型上下文长度：`4096`
   
     模型的最大上下文长度，若不清楚可填写默认值 4096。
   
   - 最大 token 上限：`4096`
   
     模型返回内容的最大 token 数量，若模型无特别说明，则可与模型上下文长度保持一致。

   - 是否支持 Vision：`是`
   
     当模型支持图片理解（多模态）勾选此项，如 `llava`。

   点击 "保存" 校验无误后即可在应用中使用该模型。

   Embedding 模型接入方式与 LLM 类似，只需将模型类型改为 Text Embedding 即可。

5. 使用 Ollama 模型

   ![](../images/C7-2-4.png)

   进入需要配置的 App 提示词编排页面，选择 Ollama 供应商下的 `llama3.1` 模型，配置模型参数后即可使用。

## FAQ

### ⚠️ 如果您使用 Docker 部署 Dify 和 Ollama ，您可能会遇到以下错误:

```
httpconnectionpool(host=127.0.0.1, port=11434): max retries exceeded with url:/cpi/chat (Caused by NewConnectionError('<urllib3.connection.HTTPConnection object at 0x7f8562812c20>: fail to establish a new connection:[Errno 111] Connection refused'))

httpconnectionpool(host=localhost, port=11434): max retries exceeded with url:/cpi/chat (Caused by NewConnectionError('<urllib3.connection.HTTPConnection object at 0x7f8562812c20>: fail to establish a new connection:[Errno 111] Connection refused'))
```

这个错误是因为 Docker 容器无法访问 Ollama 服务。 localhost 通常指的是容器本身，而不是主机或其他容器。要解决此问题，您需要将 Ollama 服务暴露给网络。

### 在 Mac 上设置环境变量

如果 `Ollama` 作为 `macOS` 应用程序运行，则应使用以下命令设置环境变量`launchctl` ：

1. 通过调用 `launchctl setenv` 设置环境变量：

    ```bash
    launchctl setenv OLLAMA_HOST "0.0.0.0"
    ```

2. 重启 Ollama 应用程序。

3. 如果以上步骤无效，可以使用以下方法：

    问题是在 docker 内部，你应该连接到 `host.docker.internal` ，才能访问 docker 的主机，所以将 `localhost` 替换为 `host.docker.internal` 服务就可以生效了：

    ```bash
    http://host.docker.internal:11434
    ```

### 在 Linux 上设置环境变量

如果 Ollama 作为 systemd 服务运行，应该使用 `systemctl` 设置环境变量：

1. 通过调用 `systemctl edit ollama.service` 编辑 systemd 服务。这将打开一个编辑器。

2. 对于每个环境变量，在 `[Service]` 部分下添加一行 `Environment` ：

    ```ini
    [Service]
    Environment="OLLAMA_HOST=0.0.0.0"
    ```

3. 保存并退出。

4. 重载 `systemd` 并重启 Ollama：

   ```bash
   systemctl daemon-reload
   systemctl restart ollama
   ```

### 在 Windows 上设置环境变量

在 Windows 上， Ollama 继承了您的用户和系统环境变量。

1. 首先通过任务栏点击 Ollama 退出程序

2. 从控制面板编辑系统环境变量

3. 为您的用户账户编辑或新建变量，比如 `OLLAMA_HOST` 、 `OLLAMA_MODELS` 等。

4. 点击 OK/Apply 应用保存

5. 在一个新的终端窗口运行 `ollama`

### 如何在我的网络上暴露 Ollama？

 Ollama 默认绑定127.0.0.1端口11434。通过 `OLLAMA_HOST` 环境变量更改绑定地址。

> 参考文档
- [dify](https://docs.dify.ai/)

---

## 22. 22_handy-ollama_C7_3._20_20LangChain_20_20RAG_20_

原始文件：handy_ollama/22_handy-ollama_C7_3._20_20LangChain_20_20RAG_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/3.%20使用%20LangChain%20搭建本地%20RAG%20应用.md -->
<!-- 导入时间：2026-06-11 14:46:56 -->

# 使用 LangChain 构建本地 RAG 应用

该教程假设您已经熟悉以下概念:

- [Chat Models](https://python.langchain.com/v0.2/docs/concepts/#chat-models)
- [Chaining runnables](https://python.langchain.com/v0.2/docs/how_to/sequence/)
- [Embeddings](https://python.langchain.com/v0.2/docs/concepts/#embedding-models)
- [Vector stores](https://python.langchain.com/v0.2/docs/concepts/#vector-stores)
- [Retrieval-augmented generation](https://python.langchain.com/v0.2/docs/tutorials/rag/)


很多流行的项目如 [llama.cpp](https://github.com/ggerganov/llama.cpp), [Ollama](https://github.com/ollama/ollama), 和 [llamafile](https://github.com/Mozilla-Ocho/llamafile) 显示了本地环境中运行大语言模型的重要性。

LangChain 与许多可以本地运行的 [开源 LLM 供应商](https://python.langchain.com/v0.2/docs/how_to/local_llms) 有集成，[Ollama](https://python.langchain.com/v0.2/docs/integrations/providers/ollama/) 便是其中之一。


## 环境设置

首先，我们需要进行环境设置。

Ollama 的 [GitHub仓库](https://github.com/ollama/ollama) 中提供了详细的说明, 简单总结如下:

- [下载](https://ollama.com/download) 并运行 Ollama 应用程序
- 从命令行, 参考 [Ollama 模型列表](https://ollama.com/library) 和 [文本嵌入模型列表](https://python.langchain.com/v0.2/docs/integrations/text_embedding/) 拉取模型。在该教程中，我们以 `llama3.1:8b` 和 `nomic-embed-text` 为例:
  - 命令行输入 `ollama pull llama3.1:8b`，拉取通用的开源大语言模型 `llama3.1:8b` 
  - 命令行输入 `ollama pull nomic-embed-text` 拉取 [文本嵌入模型](https://ollama.com/search?c=embedding) `nomic-embed-text`
- 当应用运行时，所有模型将自动在 `localhost:11434` 上启动
- 注意，你的模型选择需要考虑你的本地硬件能力，该教程的参考显存大小 `GPU Memory > 8GB`

接下来，安装本地嵌入、向量存储和模型推理所需的包。


```python
# langchain_community
%pip install -qU langchain langchain_community

# Chroma
%pip install -qU langchain_chroma

# Ollama
%pip install -qU langchain_ollama
```

    Note: you may need to restart the kernel to use updated packages.
    Note: you may need to restart the kernel to use updated packages.
    Note: you may need to restart the kernel to use updated packages.
    

You can also [see this page](/docs/integrations/text_embedding/) for a full list of available embeddings models

## 文档加载

现在让我们加载并分割一个示例文档。

我们将以 Lilian Weng 的关于 Agent 的 [博客](https://lilianweng.github.io/posts/2023-06-23-agent/) 为例。


```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://lilianweng.github.io/posts/2023-06-23-agent/")
data = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=0)
all_splits = text_splitter.split_documents(data)
```

接着，初始化向量存储。 我们使用的文本嵌入模型是 [`nomic-embed-text`](https://ollama.com/library/nomic-embed-text) 。


```python
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

local_embeddings = OllamaEmbeddings(model="nomic-embed-text")

vectorstore = Chroma.from_documents(documents=all_splits, embedding=local_embeddings)
```

现在我们得到了一个本地的向量数据库! 来简单测试一下相似度检索:


```python
question = "What are the approaches to Task Decomposition?"
docs = vectorstore.similarity_search(question)
len(docs)
```

    4


```python
docs[0]
```




    Document(metadata={'description': 'Building agents with LLM (large language model) as its core controller is a cool concept. Several proof-of-concepts demos, such as AutoGPT, GPT-Engineer and BabyAGI, serve as inspiring examples. The potentiality of LLM extends beyond generating well-written copies, stories, essays and programs; it can be framed as a powerful general problem solver.\nAgent System Overview In a LLM-powered autonomous agent system, LLM functions as the agent’s brain, complemented by several key components:', 'language': 'en', 'source': 'https://lilianweng.github.io/posts/2023-06-23-agent/', 'title': "LLM Powered Autonomous Agents | Lil'Log"}, page_content='Task decomposition can be done (1) by LLM with simple prompting like "Steps for XYZ.\\n1.", "What are the subgoals for achieving XYZ?", (2) by using task-specific instructions; e.g. "Write a story outline." for writing a novel, or (3) with human inputs.')



接下来实例化大语言模型 `llama3.1:8b` 并测试模型推理是否正常：


```python
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="llama3.1:8b",
)
```


```python
response_message = model.invoke(
    "Simulate a rap battle between Stephen Colbert and John Oliver"
)

print(response_message.content)
```

    **The scene is set: a packed arena, the crowd on their feet. In the blue corner, we have Stephen Colbert, aka "The O'Reilly Factor" himself. In the red corner, the challenger, John Oliver. The judges are announced as Tina Fey, Larry Wilmore, and Patton Oswalt. The crowd roars as the two opponents face off.**
    
    **Stephen Colbert (aka "The Truth with a Twist"):**
    Yo, I'm the king of satire, the one they all fear
    My show's on late, but my jokes are clear
    I skewer the politicians, with precision and might
    They tremble at my wit, day and night
    
    **John Oliver:**
    Hold up, Stevie boy, you may have had your time
    But I'm the new kid on the block, with a different prime
    Time to wake up from that 90s coma, son
    My show's got bite, and my facts are never done
    
    **Stephen Colbert:**
    Oh, so you think you're the one, with the "Last Week" crown
    But your jokes are stale, like the ones I wore down
    I'm the master of absurdity, the lord of the spin
    You're just a British import, trying to fit in
    
    **John Oliver:**
    Stevie, my friend, you may have been the first
    But I've got the skill and the wit, that's never blurred
    My show's not afraid, to take on the fray
    I'm the one who'll make you think, come what may
    
    **Stephen Colbert:**
    Well, it's time for a showdown, like two old friends
    Let's see whose satire reigns supreme, till the very end
    But I've got a secret, that might just seal your fate
    My humor's contagious, and it's already too late!
    
    **John Oliver:**
    Bring it on, Stevie! I'm ready for you
    I'll take on your jokes, and show them what to do
    My sarcasm's sharp, like a scalpel in the night
    You're just a relic of the past, without a fight
    
    **The judges deliberate, weighing the rhymes and the flow. Finally, they announce their decision:**
    
    Tina Fey: I've got to go with John Oliver. His jokes were sharper, and his delivery was smoother.
    
    Larry Wilmore: Agreed! But Stephen Colbert's still got that old-school charm.
    
    Patton Oswalt: You know what? It's a tie. Both of them brought the heat!
    
    **The crowd goes wild as both opponents take a bow. The rap battle may be over, but the satire war is just beginning...
    

## 构建 Chain 表达形式

我们可以通过传入检索到的文档和简单的 prompt 来构建一个 `summarization chain` 。

它使用提供的输入键值格式化提示模板，并将格式化后的字符串传递给指定的模型：


```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Summarize the main themes in these retrieved docs: {docs}"
)


# 将传入的文档转换成字符串的形式
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


chain = {"docs": format_docs} | prompt | model | StrOutputParser()

question = "What are the approaches to Task Decomposition?"

docs = vectorstore.similarity_search(question)

chain.invoke(docs)
```




    'The main themes in these documents are:\n\n1. **Task Decomposition**: The process of breaking down complex tasks into smaller, manageable subgoals is crucial for efficient task handling.\n2. **Autonomous Agent System**: A system powered by Large Language Models (LLMs) that can perform planning, reflection, and refinement to improve the quality of final results.\n3. **Challenges in Planning and Decomposition**:\n\t* Long-term planning and task decomposition are challenging for LLMs.\n\t* Adjusting plans when faced with unexpected errors is difficult for LLMs.\n\t* Humans learn from trial and error, making them more robust than LLMs in certain situations.\n\nOverall, the documents highlight the importance of task decomposition and planning in autonomous agent systems powered by LLMs, as well as the challenges that still need to be addressed.'



## 简单QA



```python
from langchain_core.runnables import RunnablePassthrough

RAG_TEMPLATE = """
You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Use three sentences maximum and keep the answer concise.

<context>
{context}
</context>

Answer the following question:

{question}"""

rag_prompt = ChatPromptTemplate.from_template(RAG_TEMPLATE)

chain = (
    RunnablePassthrough.assign(context=lambda input: format_docs(input["context"]))
    | rag_prompt
    | model
    | StrOutputParser()
)

question = "What are the approaches to Task Decomposition?"

docs = vectorstore.similarity_search(question)

# Run
chain.invoke({"context": docs, "question": question})
```




    'Task decomposition can be done through (1) simple prompting using LLM, (2) task-specific instructions, or (3) human inputs. This approach helps break down large tasks into smaller, manageable subgoals for efficient handling of complex tasks. It enables agents to plan ahead and improve the quality of final results through reflection and refinement.'



## 带有检索的QA

最后，我们带有语义检索功能的 QA 应用（本地 RAG 应用），可以根据用户问题自动从向量数据库中检索语义上最相近的文档片段：


```python
retriever = vectorstore.as_retriever()

qa_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | rag_prompt
    | model
    | StrOutputParser()
)
```


```python
question = "What are the approaches to Task Decomposition?"

qa_chain.invoke(question)
```




    'Task decomposition can be done through (1) simple prompting in Large Language Models (LLM), (2) using task-specific instructions, or (3) with human inputs. This process involves breaking down large tasks into smaller, manageable subgoals for efficient handling of complex tasks.'



## 总结

恭喜，至此，你已经完整的实现了一个基于 Langchain 框架和本地模型构建的 RAG 应用。你可以在教程的基础上替换本地模型来尝试不同模型的效果和能力，或进一步进行扩展，丰富应用的能力和表现力，或者添加更多实用有趣的功能。

---

## 23. 23_handy-ollama_C7_4._20_20LlamaIndex_20_20RAG_20_

原始文件：handy_ollama/23_handy-ollama_C7_4._20_20LlamaIndex_20_20RAG_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/4.%20使用%20LlamaIndex%20搭建本地%20RAG%20应用.md -->
<!-- 导入时间：2026-06-11 14:46:57 -->

# 使用 LlamaIndex 搭建本地 RAG 应用

## 简介

本文档将详细介绍如何使用 LlamaIndex 框架来搭建本地 RAG（Retrieval-Augmented Generation）应用。通过集成 LlamaIndex，可以在本地环境中构建一个 RAG 系统，结合检索与生成的能力，以提高信息检索的效率和生成内容的相关性。可以自定义本地知识库路径，通过 LlamaIndex 构建索引，然后利用索引进行上下文对话。

>注: 本文档包含核心代码片段和详细解释。完整代码可见 [notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C7/LlamaIndex_RAG/%E4%BD%BF%E7%94%A8LlamaIndex%E6%90%AD%E5%BB%BA%E6%9C%AC%E5%9C%B0RAG%E5%BA%94%E7%94%A8.ipynb) 。

## 1. 模型下载

本例中使用的是 `llama3.1` 模型，可以根据自身电脑配置，使用合适的模型。

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
```

## 2. 安装依赖

```bash
pip install llama-index-llms-ollama
pip install llama-index-embeddings-ollama
pip install -U llama-index-readers-file
```

## 3. 加载数据

加载当前目录下 data 文件夹中所有的文档，并加载到内存中。

```python
documents = SimpleDirectoryReader("data").load_data()
```

## 4. 构建索引

```python
Settings.embed_model = OllamaEmbedding(model_name="nomic-embed-text")

Settings.llm = Ollama(model="llama3.1", request_timeout=360.0)

index = VectorStoreIndex.from_documents(
    documents,
)
```

- `Settings.embed_model` ： 全局的 `embed_model` 属性。示例代码中将创建好的嵌入模型赋值给全局的 `embed_model` 属性；
- `Settings.llm` ： 全局的 `llm` 属性。示例代码中将创建好的语言模型赋值给全局的 `llm` 属性；
- `VectorStoreIndex.from_documents`：使用之前加载的文档构建索引，并转换成向量，便于快速检索。

通过 `Settings` 全局属性的设置，在后面的索引构建以及查询的过程中就会默认使用相应的模型。


## 5. 查询数据

```python
query_engine = index.as_query_engine()
response = query_engine.query("Datawhale是什么?")
print(response)
```

- `index.as_query_engine()`：根据之前构建好的索引，创建查询引擎。该查询引擎可以接收查询，返回检索后的响应。


## 6. 检索上下文进行对话

由于检索到的上下文可能会占用大量可用的 LLM 上下文，因此需要为聊天历史记录配置较小 token 限制！

```python
# 检索上下文进行对话
from llama_index.core.memory import ChatMemoryBuffer
memory = ChatMemoryBuffer.from_defaults(token_limit=1500)

chat_engine = index.as_chat_engine(
    chat_mode="context",
    memory=memory,
    system_prompt=(
        "You are a chatbot, able to have normal interactions."
    ),
)

response = chat_engine.chat("Datawhale是什么？")
print(response)
```

`chat_mode` 可以根据使用场景，选择合适的模式，支持的模式如下：

- `best`（默认）：使用带有查询引擎工具的代理（react 或 openai）；
- `context`：使用检索器获取上下文；
- `condense_question`：将问题进行浓缩；
- `condense_plus_context`：将问题进行浓缩并使用检索器获取上下文；
- `simple`：直接使用 LLM 的简单聊天引擎；
- `react`：使用带有查询引擎工具的 react 代理；
- `openai`：使用带有查询引擎工具的 openai 代理。

## 7. 向量索引的存储和加载

- `storage_context.persist` 存储向量索引。
- `load_index_from_storage` 加载向量索引。

```python
# 存储向量索引
persist_dir = 'data/'
index.storage_context.persist(persist_dir=persist_dir)

# 加载向量索引
from llama_index.core import StorageContext, load_index_from_storage
storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
index= load_index_from_storage(storage_context)
```

## 8. streamlit 应用

本例内容还实现了一个 streamlit 应用，具体可以查看 [app.py](https://github.com/AXYZdong/handy-ollama/blob/main/notebook/C7/LlamaIndex_RAG/app.py)

所需依赖如下：

```bash
llama_index==0.10.62
streamlit==1.36.0
```

> [!NOTE]  
> 在 `app.py` 中，为了在连续对话中不重新加载模型，可以配置环境变量 `OLLAMA_NUM_PARALLEL` 和 `OLLAMA_MAX_LOADED_MODELS`，因为支持多个模型加载，所以至少需要额外的 8G 内存。
> 
> `OLLAMA_NUM_PARALLEL`：同时处理单个模型的多个请求。
> 
> `OLLAMA_MAX_LOADED_MODELS`：同时加载多个模型。

示例展示

1. 单文本问答

![](../images/C7-4-1.png)

2. 多文本问答

![](../images/C7-4-2.png)

参考文献

- [LlamaIndex 文档](  https://docs.llamaindex.ai/en/stable/getting_started/starter_example_local/?h=ollama#load-data-and-build-an-index)

---

## 24. 24_handy-ollama_C7_5._20_20LangChain_20_20Agent

原始文件：handy_ollama/24_handy-ollama_C7_5._20_20LangChain_20_20Agent.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/5.%20使用%20LangChain%20实现本地%20Agent.md -->
<!-- 导入时间：2026-06-11 14:46:57 -->

# 使用 LangChain 实现本地 Agent

## 简介


ReAct（Reasoning and Acting）是一种将推理与行动相结合的框架，用于增强智能体在复杂任务中的表现。该框架通过将逻辑推理与实际行动紧密结合，使智能体能够在动态环境中更有效地完成任务。

![](../images/C7-5-1.png)

来源于论文：[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)

本文档介绍了如何使用 ReAct 框架在 Ollama 中实现本地代理（Agent）。通过结合 Ollama 的功能与 ReAct 的灵活性，用户能够在本地环境中创建一个高效的交互式代理。此实现能够处理复杂任务，支持多种交互模式，并且优化了任务自动化和用户体验，适合需要高实时性的本地应用场景。

>注: 本文档包含核心代码片段和详细解释。完整代码可见 [notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C7/LangChain_Agent/%E4%BD%BF%E7%94%A8LangChain%E5%AE%9E%E7%8E%B0%E6%9C%AC%E5%9C%B0Agent.ipynb) 。

## 1. 导入依赖

```python
from langchain_core.tools import tool  
from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import render_text_description
from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub
from langchain_community.chat_models import ChatOllama
```

## 2. 初始化 Agent 工具

定义 `SearchInput` 类继承 `BaseModel`，用于定义输入数据的模式。

`@tool(args_schema=SearchInput)` 使用工具装饰器装饰 `weather_forecast` 函数，并指定其输入模式为 `SearchInput`。


```python
class SearchInput(BaseModel):
    location: str = Field(description="location to search for")  # 定义一个 Pydantic 模型，用于描述输入模式，并提供描述信息

@tool(args_schema=SearchInput)
def weather_forecast(location: str):
    """天气预报工具。"""
    print(f"Weather for {location}")  # 打印要预报天气的位置
    return f"A dummy forecast for {location}"  # 返回给定位置的虚拟天气预报
```

## 3. 本地运行

在本例中使用 `gemma:2b` 模型，对于不同类型的模型，输出结果可能会很不一样（随机性比较大）。

```python
llm = ChatOllama(model="gemma:2b")  # 初始化 ChatOllama 模型，使用 "gemma:2b"
tools = [weather_forecast]  # 使用 weather_forecast 工具
prompt = hub.pull("hwchase17/react-json")  # 从 hub 拉取特定提示
prompt = prompt.partial(
    tools=render_text_description(tools),  # 为提示呈现工具的文本描述
    tool_names=", ".join([t.name for t in tools]),  # 将工具名称连接成一个以逗号分隔的字符串
)
agent = create_react_agent(llm, tools, prompt)  # 使用 llm、工具和自定义提示创建代理
agent_executor = AgentExecutor(agent=agent, tools=tools, handle_parsing_errors=True, verbose=False, format="json")  # 使用指定参数初始化 AgentExecutor
print(agent_executor.invoke({"input":"What is the weather in Paris?"}))  # 使用测试输入调用代理并打印结果
```

## 使用对话历史

在使用对话历史时，需要使用 `react-chat` Prompt 模板。在 invoke 时，加入 `chat_history`。

```python
# 拉去特定提示，注意此处使用的是 react-chat
prompt = hub.pull("hwchase17/react-chat")

# 构建 ReAct agent
agent_history = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent_history, tools=tools, verbose=False)

agent_executor.invoke(
    {
        "input": "what's my name? Only use a tool if needed, otherwise respond with Final Answer",
        "chat_history": "Human: Hi! My name is Bob\nAI: Hello Bob! Nice to meet you",
    }
)
```


参考资料

[1] https://react-lm.github.io/

[2] https://python.langchain.com/v0.1/docs/modules/agents/agent_types/react/

---

## 25. 25_handy-ollama_C7_6._20_20LlamaIndex_20_20Agent

原始文件：handy_ollama/25_handy-ollama_C7_6._20_20LlamaIndex_20_20Agent.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/6.%20使用%20LlamaIndex%20实现本地%20Agent.md -->
<!-- 导入时间：2026-06-11 14:46:58 -->

# 使用 LlamaIndex 实现本地 Agent

## 简介

本文档介绍了如何使用 LlamaIndex 中的 `ReActAgent` 结合 Ollama 实现一个简单的本地 Agent。

本文档中使用的 LLM 为 qwen2:0.5b 模型，由于不同模型调用 tools 的能力不同，可以自行尝试使用不同的模型实现 Agent。

>注: 本文档包含核心代码片段和详细解释。完整代码可见 [notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C7/LlamaIndex_Agent/%E4%BD%BF%E7%94%A8LlamaIndex%E5%AE%9E%E7%8E%B0%E6%9C%AC%E5%9C%B0Agent.ipynb) 。

## 1. 导入依赖

```python
from llama_index.core.tools import FunctionTool
from llama_index.core.agent import ReActAgent
from llama_index.llms.ollama import Ollama
```

## 2. 初始化 Agent 工具


```python
# Define tools
def multiply(a: float, b: float) -> float:
    """Multiply two integers and return the result integer"""
    return a * b

# Create FunctionTool instances
multiply_tool = FunctionTool.from_defaults(
    fn=multiply,
    name="MultiplyTool",
    description="A tool that multiplies two floats.",
    return_direct=True
)
```

## 3. 初始化 LLM 和 Agent

```python
# Initialize LLM
llm = Ollama(model="qwen2:0.5b", request_timeout=360.0)

# Initialize ReAct agent with tools
agent = ReActAgent.from_tools([multiply_tool], llm=llm, verbose=True)
```

## 4. 进行对话

- 直接使用 LLM 对话。

```python
# direct response
res_llm = llm.complete("What is 2.3 × 4.8 ? Calculate step by step")
print(res_llm)
```

输出结果：

```txt
To calculate \( 2.3 \times 4.8 \), you can follow these steps:

1. **Perform the multiplication:** When multiplying decimals, simply multiply the numerators (the top numbers) to get the numerator of the product.

   \[
   2.3 \times 4.8 = 9.44
   \]

2. **Multiply the denominators (bottom numbers)**

   The denominator of \(4.8\) is not affected by the multiplication because it does not contain a factor that can affect its value or determine the result.

3. **Calculate the product**  
   
   Since there are no common factors between the numerator and the denominator, the calculation is:

   \[
   9.44 = 2.3 \times 2.3
   \]

   This multiplication does not give you a new number because \(2.3\) and \(2.3\) are already multiplied to get 5.6.

So, \(2.3 \times 4.8 = 9.44\).
```

- LLM 调用 Agent 对话。

```python
# use agent
response = agent.chat("What is 2.3 × 4.8 ? Calculate step by step")
response.response
```

输出结果：

```txt
> Running step 9227846e-d630-4ce2-a760-c8e90366dc6c. Step input: What is 2.3 × 4.8 ? Calculate step by step
Thought: The task is asking to multiply two numbers, 2.3 and 4.8, then to calculate this multiplication step by step.
Action: MultiplyTool
Action Input: {'a': 2.3, 'b': 4.8}
Observation: 11.04
```


参考资料

[1] https://docs.llamaindex.ai/en/stable/examples/agent/react_agent/

---

## 26. 26_handy-ollama_C7_7._20_20DeepSeek_20R1_20_20Ollama_20_20RAG_20_

原始文件：handy_ollama/26_handy-ollama_C7_7._20_20DeepSeek_20R1_20_20Ollama_20_20RAG_20_.md

<!-- 来源：https://datawhalechina.github.io/handy-ollama/C7/7.%20使用%20DeepSeek%20R1%20和%20Ollama%20实现本地%20RAG%20应用.md -->
<!-- 导入时间：2026-06-11 14:46:58 -->

# 使用 DeepSeek R1 和 Ollama 实现本地 RAG 应用

## 简介

本文档详细介绍如何利用 DeepSeek R1 和 Ollama 构建本地化的 RAG（检索增强生成）应用。同时也是对 [使用 LangChain 搭建本地 RAG 应用](https://github.com/datawhalechina/handy-ollama/blob/main/docs/C7/3.%20%E4%BD%BF%E7%94%A8%20LangChain%20%E6%90%AD%E5%BB%BA%E6%9C%AC%E5%9C%B0%20RAG%20%E5%BA%94%E7%94%A8.md) 的补充。

我们将通过实例演示完整的实现流程，包括文档处理、向量存储、模型调用等关键步骤。本教程选用 DeepSeek-R1 1.5B 作为基础语言模型。考虑到不同模型具有各自的特点和性能表现，读者可以根据实际需求选择其他合适的模型来实现 RAG 系统。

>注: 本文档包含核心代码片段和详细解释。完整代码可见 [notebook](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C7/DeepSeek_R1_RAG/%E4%BD%BF%E7%94%A8%20DeepSeek%20R1%20%E5%92%8C%20Ollama%20%E5%AE%9E%E7%8E%B0%E6%9C%AC%E5%9C%B0%20RAG%20%E5%BA%94%E7%94%A8.ipynb) 。
## 前期准备

首先，我们需要下载 Ollama 以及配置相关环境。

Ollama 的 [GitHub仓库](https://github.com/ollama/ollama) 中提供了详细的说明，简单总结如下:

Step1，下载 Ollama。

[下载](https://ollama.com/download) 并双击运行 Ollama 应用程序。

![](../images/C7-7-1.png)

Step2，验证安装。

在命令行输入 `ollama`，如果出现以下信息，说明 Ollama 已经成功安装。

![](../images/C7-7-2.png)

Step3，拉取模型。

- 从命令行，参考 [Ollama 模型列表](https://ollama.com/library) 和 [文本嵌入模型列表](https://python.langchain.com/v0.2/docs/integrations/text_embedding/) 拉取模型。在该教程中，我们以 `deepseek-r1:1.5b` 和 `nomic-embed-text` 为例:
  - 命令行输入 `ollama pull deepseek-r1:1.5b`，拉取通用的开源大语言模型 `deepseek-r1:1.5b`；（拉取模型时，可能比较缓慢。如果出现拉取错误，可以重新输入指令拉取）
  - 命令行输入 `ollama pull nomic-embed-text` 拉取 [文本嵌入模型](https://ollama.com/search?c=embedding) `nomic-embed-text`。

- 当应用运行时，所有模型将自动在 `localhost:11434` 上启动。

- 注意，你的模型选择需要考虑你的本地硬件能力，该教程的参考显存大小 `CPU Memory > 8GB`。

Step4，部署模型。

命令行窗口运行以下命令，部署模型。

```bash
ollama run deepseek-r1:1.5b
```
![](../images/C7-7-3.png)

> 也可以从命令行直接运行部署模型，例如 `ollama run deepseek-r1:1.5b`。

![](../images/C7-7-4.png)

---

>**注意如果只想使用 Ollama 部署 DeepSeek R1 模型则无需进行以下步骤。**

Step5，安装依赖。

```bash
# langchain_community
pip install langchain langchain_community

# Chroma
pip install langchain_chroma

# Ollama
pip install langchain_ollama
```
---
完成前期准备工作后，让我们开始逐步构建基于 LangChain、Ollama 和 DeepSeek R1 的本地 RAG 应用。下面将详细介绍具体实现步骤。

## 1. 文档加载

加载 PDF 文档并将其切分为适当大小的文本块。

```python
from langchain_community.document_loaders import PDFPlumberLoader

file = "DeepSeek_R1.pdf"

# Load the PDF
loader = PDFPlumberLoader(file)
docs = loader.load()

from langchain.text_splitter import RecursiveCharacterTextSplitter
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=0)
all_splits = text_splitter.split_documents(docs)
```

## 2. 初始化向量存储

使用 Chroma 数据库存储文档向量，并配置 Ollama 提供的嵌入模型。

```python
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

local_embeddings = OllamaEmbeddings(model="nomic-embed-text")

vectorstore = Chroma.from_documents(documents=all_splits, embedding=local_embeddings)
```

## 3. 构建 Chain 表达式

设置模型和提示模板，构建处理链。

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="deepseek-r1:1.5b",
)

prompt = ChatPromptTemplate.from_template(
    "Summarize the main themes in these retrieved docs: {docs}"
)

# 将传入的文档转换成字符串的形式
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


chain = {"docs": format_docs} | prompt | model | StrOutputParser()

question = "What is the purpose of the DeepSeek project?"

docs = vectorstore.similarity_search(question)

chain.invoke(docs)
```

## 4. 带有检索的 QA

整合检索和问答功能。

```python
from langchain_core.runnables import RunnablePassthrough

RAG_TEMPLATE = """
You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Use three sentences maximum and keep the answer concise.

<context>
{context}
</context>

Answer the following question:

{question}"""

rag_prompt = ChatPromptTemplate.from_template(RAG_TEMPLATE)

retriever = vectorstore.as_retriever()

qa_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | rag_prompt
    | model
    | StrOutputParser()
)

question = "What is the purpose of the DeepSeek project?"

# Run
qa_chain.invoke(question)
```

## 总结

本教程详细介绍了如何使用 DeepSeek R1 和 Ollama 构建本地化的 RAG 应用系统。我们通过四个主要步骤实现了完整的功能：

1. **文档处理**：使用 PDFPlumberLoader 加载 PDF 文档，并通过 RecursiveCharacterTextSplitter 将文本切分成适当大小的块。

2. **向量存储**：利用 Chroma 数据库和 Ollama 的嵌入模型建立向量存储系统，为后续的相似度检索提供基础。

3. **Chain 构建**：设计并实现处理链，将文档处理、提示模板和模型响应整合成流程化的处理过程。

4. **RAG 实现**：通过整合检索和问答功能，实现了完整的检索增强生成系统，能够基于文档内容回答用户问询。

通过本教程，可以快速搭建起自己的本地 RAG 系统，并根据实际需求进行定制化改进。建议在实践中多尝试不同的模型和参数配置，以获得最佳的使用效果。

>注: 使用 streamlit 或 FastAPI 等工具，可以将本地 RAG 应用部署为 Web 服务，实现更广泛的应用场景。
>
>仓库中也提供了 [`app.py`](https://github.com/datawhalechina/handy-ollama/blob/main/notebook/C7/DeepSeek_R1_RAG/app.py) 文件，可以直接运行该文件，启动 Web 服务。 参考文档 [Build a RAG System with DeepSeek R1 & Ollama](https://apidog.com/blog/rag-deepseek-r1-ollama/)。
> 注意：运行该代码前，要提前运行 Ollama 服务。

对话页面如下：

![](../images/C7-7-5.png)

