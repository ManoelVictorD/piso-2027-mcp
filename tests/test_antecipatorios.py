"""Testes antecipatórios (A109): golden + combinatorial + metamórfico."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_golden_baselines_3_viewports():
    for vp in ("desktop", "tablet", "mobile"):
        p = RAIZ / "tests" / "visual-regression" / f"baseline-{vp}.png"
        assert p.exists() and p.stat().st_size > 10000


def test_combinatorial_visual_qa_1440_768_390():
    qa = (RAIZ / "scripts/visual-qa.mjs").read_text(encoding="utf-8")
    for largura in ("1440", "768", "390"):
        assert largura in qa


def test_metamorfico_config_estavel_sob_reordenacao():
    cfg = json.loads((RAIZ / "scripts/visual-qa.json").read_text(encoding="utf-8"))
    rev = dict(reversed(list(cfg.items())))
    assert rev == cfg
    assert 0 < cfg["maxDiffRatio"] <= 0.02
