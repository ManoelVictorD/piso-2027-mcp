"""Estados da UI (A95): carregando no HTML inicial, removido na
inicialização; vazio e erro com recuperação presentes na interface."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_estado_carregando_presente_e_removido():
    html = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
    assert 'data-estado="carregando"' in html
    assert "Carregando" in html
    app = (RAIZ / "docs/app.js").read_text(encoding="utf-8")
    assert 'data-estado="carregando"' in app and "remove()" in app


def test_estados_vazio_e_erro_presentes():
    fonte = (RAIZ / "docs/app.js").read_text(encoding="utf-8") + (RAIZ / "docs/index.html").read_text(encoding="utf-8")
    assert any(t in fonte.lower() for t in ("vazio", "empty", "sem resultados", "nenhum"))
    assert any(t in fonte.lower() for t in ("erro", "error", "falha"))
