"""Lanza el MCP de Google Ads cargando las variables GOOGLE_* desde .env.

Se ejecuta con el Python del venv de D:\\proyectos\\google-ads-mcp (ver .mcp.json).
"""
import os
from pathlib import Path

env_path = Path(__file__).with_name(".env")
for line in env_path.read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if line.startswith("GOOGLE_") and "=" in line:
        key, value = line.split("=", 1)
        os.environ[key.strip()] = value.strip().strip('"')

from ads_mcp.server import run_server  # noqa: E402

run_server()
