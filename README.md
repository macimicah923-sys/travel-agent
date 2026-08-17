# Travel Agent

一个用于学习和实践 Agent、MCP、RAG 与工具调用的 AI 旅游规划平台。

## 环境

- Python 3.13
- Conda
- FastAPI
- MCP Python SDK
- SQLAlchemy + Alembic
- Ruff + pytest

## 本地开发

```powershell
conda env create -f environment.yml
conda activate travel-agent
ruff check .
pytest
```

复制 `.env.example` 为 `.env`，再填写本地配置。不要提交 `.env`。
