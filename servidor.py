from __future__ import annotations

import os

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "api.principal:app",
        host="0.0.0.0",
        port=int(os.environ.get("PORT") or 8000),
    )
