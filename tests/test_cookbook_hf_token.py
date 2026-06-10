"""Regression guards for Cookbook Hugging Face token persistence.

The Settings UI previously could show "Saved" after only updating local
browser state. A later download then omitted hf_token and the backend had no
stored token to export into the tmux runner.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COOKBOOK_JS = (ROOT / "static/js/cookbook.js").read_text(encoding="utf-8")
HWFIT_JS = (ROOT / "static/js/cookbook-hwfit.js").read_text(encoding="utf-8")
ROUTES = (ROOT / "routes/cookbook_routes.py").read_text(encoding="utf-8")


def test_hf_token_save_flushes_to_server_before_saved_marker():
    assert "async function _saveHfTokenToServer(token)" in COOKBOOK_JS
    assert "env: { ..._envState, hfToken: token }" in COOKBOOK_JS
    assert "await _saveHfTokenToServer(val)" in COOKBOOK_JS
    assert "Failed to save HF token:" in COOKBOOK_JS


def test_hf_token_input_has_single_authoritative_owner():
    assert "getElementById('hwfit-hftoken')" in COOKBOOK_JS
    assert "getElementById('hwfit-hftoken')" not in HWFIT_JS


def test_model_download_falls_back_to_process_hf_token_env():
    assert "def _load_configured_hf_token() -> str:" in ROUTES
    assert 'os.environ.get("HF_TOKEN", "").strip()' in ROUTES
    assert 'os.environ.get("HUGGING_FACE_HUB_TOKEN", "").strip()' in ROUTES
    assert "req.hf_token or _load_configured_hf_token()" in ROUTES
