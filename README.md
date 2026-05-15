# Running a Local Llama Model with LitGPT

This guide explains how to download, save, and run a local Llama model using [LitGPT](https://github.com/Lightning-AI/litgpt?utm_source=chatgpt.com).

---

# 1. Install LitGPT

```bash
pip install litgpt
```

---

# 2. Download the Model Locally

Download the model weights once and store them locally:

```bash
litgpt download meta-llama/Meta-Llama-3-8B-Instruct
```

This creates a local checkpoint directory:

```text
checkpoints/
└── meta-llama/
    └── Meta-Llama-3-8B-Instruct/
        ├── model_config.yaml
        ├── lit_model.pth
        ├── tokenizer.json
        └── ...
```

---

# 3. Load the Local Model

Use the local checkpoint path with `litgpt.LLM.load()`:

```python
import litgpt

self.llm = litgpt.LLM.load(
    "checkpoints/meta-llama/Meta-Llama-3-8B-Instruct"
)
```

This runs entirely from local files after the initial download.

---

# 4. Example Prompt Generation

```python
import litgpt

llm = litgpt.LLM.load(
    "checkpoints/meta-llama/Meta-Llama-3-8B-Instruct"
)

response = llm.generate(
    "Explain quantum computing in simple terms.",
    max_new_tokens=100
)

print(response)
```

---

# 5. Using a Custom Model Directory

You can move the downloaded model anywhere on your system:

```python
self.llm = litgpt.LLM.load("/models/llama3-8b")
```

Example directory structure:

```text
/models/
└── llama3-8b/
    ├── lit_model.pth
    ├── tokenizer.json
    ├── model_config.yaml
    └── ...
```

---

# 6. Offline Usage

After downloading the checkpoint once, the model can run fully offline.

No additional downloads are required as long as the checkpoint directory contains:

- `lit_model.pth`
- `tokenizer.json`
- `model_config.yaml`

---

# Alternative: Save a Hugging Face Model Locally

If you are using Hugging Face Transformers instead of LitGPT:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "meta-llama/Meta-Llama-3-8B-Instruct"
save_path = "./local_llama"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

tokenizer.save_pretrained(save_path)
model.save_pretrained(save_path)
```

Load it later with:

```python
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained("./local_llama")
```

---

# Summary

## Download Model

```bash
litgpt download meta-llama/Meta-Llama-3-8B-Instruct
```

## Load Local Model

```python
litgpt.LLM.load(
    "checkpoints/meta-llama/Meta-Llama-3-8B-Instruct"
)
```

## Run Offline

Once downloaded, the model can be used without internet access.

---

# Run On Lightning AI

Open Lightning AI and run the `server.py` script with:

```bash
python server.py
```

Find the URL and the headers to connect to the server via the API builder in Lightning AI.

Replace `SERVER_URL` and `HEADERS` in `client.py` and run the latter on your local machine (after creating a virtual enviromnent and installing the dependencies in `requirements.txt`) with:

```bash
python client.py
```
