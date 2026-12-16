<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# AI & ML

Local inference, embeddings, vector search, model tooling.

**Intents:** run a model locally; embeddings / semantic search; vector database; fine-tune or evaluate a model

| Tool | In → out | Interface |
|---|---|---|
| Chroma (`chroma`) | documents/embeddings → nearest matches | library, service |
| ComfyUI (`comfyui`) | workflow graph + prompt → generated images | service, api, desktop-app |
| Diffusers (HF) (`diffusers`) | prompt + model id → generated images | library |
| FAISS (`faiss`) | embedding vectors → nearest-neighbor ids/distances | library |
| Hugging Face Hub / transformers (`huggingface`) | model id + input → model outputs, downloaded weights | library, cli, api |
| LangChain (`langchain`) | prompts/tools/docs → LLM app behavior | library |
| llama.cpp (`llama-cpp`) | .gguf model + prompt → generated text, embeddings | cli, library, service |
| LlamaIndex (`llamaindex`) | documents + query → grounded answers + sources | library |
| Ollama (`ollama`) | model name + prompt → generated text, local API | cli, service, api |
| pgvector (`pgvector`) | vectors in Postgres → nearest rows by SQL | library, service |
| PyTorch (`pytorch`) | tensors/data → trained model, predictions | library |
| Qdrant (`qdrant`) | vectors + payloads + query → nearest matches | service, api |
| Sentence Transformers (`sentence-transformers`) | texts → embedding vectors, similarity scores | library |
| vLLM (`vllm`) | HF model + prompts → generated text API | service, library, api |

### Chroma (`chroma`)

Embeddable vector DB for AI apps; quick RAG prototypes in Python/JS.

- **Reach for it when:** quick RAG prototype vector store
- **Interface:** library, service
- **In → out:** documents/embeddings → nearest matches
- **Install:** `pip install chromadb`
- **Usage:** `import chromadb; c = chromadb.Client(); c.create_collection('docs')`
- **Constraints:** headless n/a · GPU none · network optional · linux, macos, windows
- **Alternatives:** qdrant, faiss
- **Verify:** add doc, query returns it
- **License:** Apache-2.0 · **Docs:** https://docs.trychroma.com/ · checked 2026-12-16

### ComfyUI (`comfyui`)

Node-graph Stable Diffusion/Flux image generation; API for pipelines.

- **Reach for it when:** local image generation with control; repeatable diffusion workflows via API
- **Interface:** service, api, desktop-app
- **In → out:** workflow graph + prompt → generated images
- **Install:** `github.com/comfyanonymous/ComfyUI (clone + pip install -r requirements.txt)`
- **Usage:** `python main.py --listen 127.0.0.1 --port 8188`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - Model files are separate multi-GB downloads with their own licenses.
- **Alternatives:** automatic1111
- **Verify:** queued workflow returns an image; same seed reproduces it
- **License:** GPL-3.0 · **Docs:** https://github.com/comfyanonymous/ComfyUI · checked 2026-12-16

### Diffusers (HF) (`diffusers`)

Diffusion models in Python: Stable Diffusion/Flux pipelines, training utilities.

- **Reach for it when:** image generation in a Python pipeline
- **Interface:** library
- **In → out:** prompt + model id → generated images
- **Install:** `pip install diffusers`
- **Usage:** `from diffusers import DiffusionPipeline; p = DiffusionPipeline.from_pretrained('stabilityai/stable-diffusion-xl-base-1.0')`
- **Constraints:** headless n/a · GPU optional · network required · linux, macos, windows
- **Alternatives:** comfyui
- **Verify:** fixed seed output saved and viewed; dimensions as set
- **License:** Apache-2.0 (models vary) · **Docs:** https://huggingface.co/docs/diffusers · checked 2026-12-16

### FAISS (`faiss`)

Fast similarity search over dense vectors (Meta); in-process index.

- **Reach for it when:** vector similarity search in-process; ANN index without a server
- **Interface:** library
- **In → out:** embedding vectors → nearest-neighbor ids/distances
- **Install:** `pip install faiss-cpu`
- **Usage:** `import faiss; idx = faiss.IndexFlatL2(384)`
- **Constraints:** headless n/a · GPU optional · network none · linux, macos, windows
- **Alternatives:** qdrant, pgvector
- **Verify:** query with a stored vector returns itself at distance ~0
- **License:** MIT · **Docs:** https://github.com/facebookresearch/faiss · checked 2026-12-16

### Hugging Face Hub / transformers (`huggingface`)

Model/dataset hub + transformers library: download and run thousands of models.

- **Reach for it when:** find/download pretrained models; run NLP/vision/audio models in Python
- **Interface:** library, cli, api
- **In → out:** model id + input → model outputs, downloaded weights
- **Install:** `pip install transformers huggingface_hub`
- **Usage:** `from transformers import pipeline; pipeline('sentiment-analysis')('great!')`
- **Constraints:** headless n/a · GPU optional · network required · linux, macos, windows
  - Each model's license is its own — check the model card.
- **Alternatives:** ollama
- **Verify:** pipeline output shape/labels sane on a known input
- **License:** Apache-2.0 (models vary) · **Docs:** https://huggingface.co/docs/transformers · checked 2026-12-16

### LangChain (`langchain`)

LLM app framework: chains, tools, retrievers, agents in Python/JS.

- **Reach for it when:** compose LLM + tools + retrieval app
- **Interface:** library
- **In → out:** prompts/tools/docs → LLM app behavior
- **Install:** `pip install langchain`
- **Usage:** `from langchain_core.prompts import ChatPromptTemplate`
- **Constraints:** headless n/a · GPU none · network required · linux, macos, windows
  - Fast-moving API; pin versions. Often plain SDK calls are simpler — compare first.
- **Alternatives:** llamaindex
- **Verify:** end-to-end run on a fixed prompt with expected tool call
- **License:** MIT · **Docs:** https://python.langchain.com/ · checked 2026-12-16

### llama.cpp (`llama-cpp`)

Fast C++ LLM inference (GGUF), CPU-friendly, server + CLI + embeddings.

- **Reach for it when:** efficient local LLM inference; embeddings from a GGUF model
- **Interface:** cli, library, service
- **In → out:** .gguf model + prompt → generated text, embeddings
- **Install:** `build from github.com/ggml-org/llama.cpp`
- **Usage:** `./llama-cli -m model.gguf -p 'Hello'`
- **Constraints:** headless yes · GPU optional · network none · linux, macos, windows
- **Alternatives:** ollama, vllm
- **Verify:** generation coherent; eval speed reported
- **License:** MIT · **Docs:** https://github.com/ggml-org/llama.cpp · checked 2026-12-16

### LlamaIndex (`llamaindex`)

Data framework for LLM apps: ingestion, indexing, RAG query engines.

- **Reach for it when:** RAG over your documents; index/query private data with an LLM
- **Interface:** library
- **In → out:** documents + query → grounded answers + sources
- **Install:** `pip install llama-index`
- **Usage:** `from llama_index.core import VectorStoreIndex, SimpleDirectoryReader`
- **Constraints:** headless n/a · GPU none · network required · linux, macos, windows
- **Alternatives:** langchain
- **Verify:** answer cites the right source chunk for a known question
- **License:** MIT · **Docs:** https://docs.llamaindex.ai/ · checked 2026-12-16

### Ollama (`ollama`)

Run open LLMs locally with one command; HTTP API compatible-ish with chat clients.

- **Reach for it when:** run an open LLM locally; local chat API for apps
- **Interface:** cli, service, api
- **In → out:** model name + prompt → generated text, local API
- **Install:** `curl -fsSL https://ollama.com/install.sh | sh`
- **Usage:** `ollama run llama3.1 'Explain DNS in one sentence'`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - Downloads multi-GB models; RAM/VRAM decides usable size.
- **Alternatives:** llama-cpp, vllm
- **Verify:** model answers; /api/tags lists it; tokens/sec sane for hardware
- **License:** MIT · **Docs:** https://ollama.com/ · checked 2026-12-16

### pgvector (`pgvector`)

Vector similarity inside PostgreSQL; SQL + embeddings in one database.

- **Reach for it when:** vector search without a second database; hybrid SQL filter + ANN
- **Interface:** library, service
- **In → out:** vectors in Postgres → nearest rows by SQL
- **Install:** `CREATE EXTENSION vector; (package per distro)`
- **Usage:** `SELECT * FROM items ORDER BY embedding <-> '[0.1,0.2]' LIMIT 5;`
- **Constraints:** headless n/a · GPU none · network optional · linux, macos, windows
- **Alternatives:** qdrant, faiss
- **Verify:** extension listed in pg_extension; self-query distance ~0
- **License:** PostgreSQL License · **Docs:** https://github.com/pgvector/pgvector · checked 2026-12-16

### PyTorch (`pytorch`)

Deep learning framework: tensors, training, inference, export.

- **Reach for it when:** train/fine-tune neural nets; custom model inference
- **Interface:** library
- **In → out:** tensors/data → trained model, predictions
- **Install:** `pip install torch`
- **Usage:** `import torch; print(torch.cuda.is_available())`
- **Constraints:** headless n/a · GPU optional · network none · linux, macos, windows
- **Alternatives:** jax, tensorflow
- **Verify:** device availability as expected; loss decreases on a toy batch
- **License:** BSD-3-Clause · **Docs:** https://pytorch.org/ · checked 2026-12-16

### Qdrant (`qdrant`)

Vector database service: filtered ANN search, payloads, HTTP/gRPC API.

- **Reach for it when:** production vector search service; filtered semantic search
- **Interface:** service, api
- **In → out:** vectors + payloads + query → nearest matches
- **Install:** `docker run -p 6333:6333 qdrant/qdrant`
- **Usage:** `curl http://localhost:6333/collections`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** faiss, pgvector, chroma
- **Verify:** upsert a point, search returns it first
- **License:** Apache-2.0 · **Docs:** https://qdrant.tech/documentation/ · checked 2026-12-16

### Sentence Transformers (`sentence-transformers`)

Text embeddings + semantic search/reranking models in Python.

- **Reach for it when:** embed text for semantic search; similarity/clustering of texts
- **Interface:** library
- **In → out:** texts → embedding vectors, similarity scores
- **Install:** `pip install sentence-transformers`
- **Usage:** `from sentence_transformers import SentenceTransformer; m = SentenceTransformer('all-MiniLM-L6-v2'); m.encode(['hello'])`
- **Constraints:** headless n/a · GPU optional · network optional · linux, macos, windows
  - Downloads model first use; dimension must match the vector store index.
- **Alternatives:** huggingface
- **Verify:** embedding shape (n, dim); near-duplicate texts score highest
- **License:** Apache-2.0 · **Docs:** https://www.sbert.net/ · checked 2026-12-16

### vLLM (`vllm`)

High-throughput LLM serving on GPU; OpenAI-compatible API.

- **Reach for it when:** serve an LLM to many users on GPU; OpenAI-compatible local endpoint
- **Interface:** service, library, api
- **In → out:** HF model + prompts → generated text API
- **Install:** `pip install vllm`
- **Usage:** `vllm serve Qwen/Qwen2.5-7B-Instruct`
- **Constraints:** headless yes · GPU required · network optional · linux, macos, windows
  - GPU memory is the constraint; model download on first run.
- **Alternatives:** ollama, llama-cpp
- **Verify:** /v1/models lists model; chat completion returns
- **License:** Apache-2.0 · **Docs:** https://docs.vllm.ai/ · checked 2026-12-16
