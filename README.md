# TicketRoute-ZH · 中文客服工单分流

输入 UTF-8 文本，每行一条工单。模型按主要诉求分为物流、退款、发票、账号或其他。每行输出一个 JSON 对象，可按行号回查。

## 本地运行

需要 Python 3.10 以上和支持 JSON 对象输出的 OpenAI 兼容模型服务。Python 客户端只用标准库。实测使用 llama.cpp 和 Qwen3-4B-Instruct-2507 的 Q4_K_M 量化版。准备好 [GGUF 权重](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF) 和 [llama-server](https://github.com/ggml-org/llama.cpp/releases)，将命令中的路径换成本机模型文件。

```sh
llama-server -m /path/to/model.gguf --alias q3.gguf --host 127.0.0.1 --port 18765 -c 8192
```

另开终端，在仓库根目录先运行示例，再换成自己的文件。

```sh
python -X utf8 route.py
python -X utf8 route.py input.txt
```

环境变量 `LLM_URL` 默认为 `http://127.0.0.1:18765/v1/chat/completions`，`LLM_MODEL` 默认为 `q3.gguf`。更换服务会改变文本发送地址，客户端适用于无需鉴权的服务。用 `python -m unittest -v` 运行离线单元测试。

## 示例与限制

示例中四条工单依次归为物流、退款、发票和账号。第三条返回的依据为「请把电子发票发到 [邮箱]。」

请求前用正则遮盖常见大陆手机号和邮箱。姓名、地址等信息仍可能存在。脱敏后超过 1,500 字的工单、未知类别或无法在原文中找到依据的结果进入人工复核。原文匹配无法保证分类正确。

以上为合成示例，模型输出会随版本变化。
