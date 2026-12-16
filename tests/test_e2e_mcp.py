"""E2E MCP real — handshake com cliente oficial do SDK, stdio + Streamable HTTP."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client

REPO = Path(__file__).resolve().parent.parent
ENV = {**os.environ, "PYTHONPATH": str(REPO / "src")}
FERRAMENTAS = {
    "piso_por_ano",
    "piso_vigente",
    "piso_projecao_2027",
    "piso_formula",
    "piso_efeitos",
    "piso_comparar",
    "piso_simular_percentual",
    "piso_base_info",
}


def _texto(result) -> str:
    return "\n".join(b.text for b in result.content if b.type == "text")


def _json(result) -> dict:
    texto = _texto(result)
    assert texto.startswith("[DADOS DO PISO SALARIAL")
    return json.loads(texto.split("\n", 1)[1])


@pytest.mark.asyncio
async def test_e2e_stdio():
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "piso_2027_mcp", "--transport", "stdio"], env=ENV
    )
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            lista = await sessao.list_tools()
            assert {t.name for t in lista.tools} == FERRAMENTAS
            for tool in lista.tools:
                props = set((tool.input_schema or {}).get("properties", {}))
                assert not props & {"cnpj", "cpf", "nome", "empresa", "matricula", "senha"}
            dados = _json(await sessao.call_tool("piso_base_info", {}))
            assert dados["versao"] == "2026.12.16"
            dados = _json(await sessao.call_tool("piso_por_ano", {"ano": 2027}))
            assert dados["piso"]["status"] == "projetado" and dados["piso"]["oficial"] is False
            assert dados["piso"]["valor"] == "R$ 1.743,00"
            dados = _json(await sessao.call_tool("piso_efeitos", {"ano": 2027}))
            das = next(e for e in dados["efeitos"] if e["id"] == "das-mei-inss-5")
            assert das["valor"] == "R$ 87,15" and das["oficial"] is False
            resultado = await sessao.call_tool("piso_por_ano", {"ano": 2030})
            assert "Argumentos inválidos" in _texto(resultado)


@pytest.mark.asyncio
async def test_e2e_streamable_http():
    porta = 18769
    proc = subprocess.Popen(  # noqa: S603 — comando fixo, sem entrada externa
        [sys.executable, "-m", "piso_2027_mcp", "--transport", "streamable-http", "--port", str(porta)],
        cwd=REPO,
        env=ENV,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", porta), timeout=1):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("servidor streamable-http não subiu")
        async with streamable_http_client(f"http://127.0.0.1:{porta}/mcp") as (leitura, escrita):
            async with ClientSession(leitura, escrita) as sessao:
                await sessao.initialize()
                assert {t.name for t in (await sessao.list_tools()).tools} == FERRAMENTAS
                dados = _json(await sessao.call_tool("piso_comparar", {"ano_base": 2026, "ano_alvo": 2027}))
                assert dados["diferenca"] == "R$ 122,00" and dados["alvo_e_projecao"] is True
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
