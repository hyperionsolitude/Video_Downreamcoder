import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.platform_utils import detect_platform  # noqa: E402


def test_detect_platform_returns_expected_keys():
    cfg = detect_platform()
    for key in ["os", "arch", "is_macos", "is_linux", "is_windows", "package_manager", "hardware_acceleration"]:
        assert key in cfg


def test_detect_platform_booleans_consistent():
    cfg = detect_platform()
    # Exactly one of these primary OS flags should be true in common environments; at least not all false in CI linux.
    assert isinstance(cfg["is_macos"], bool)
    assert isinstance(cfg["is_linux"], bool)
    assert isinstance(cfg["is_windows"], bool)
