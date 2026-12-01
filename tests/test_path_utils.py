import sys
import types
from pathlib import Path

# Mock streamlit before importing app.path_utils
st = types.ModuleType("streamlit")
st.session_state = {}
sys.modules.setdefault("streamlit", st)

# Ensure repo root on path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.path_utils import normalize_filename, is_youtube_url, get_folder_name_from_url  # noqa: E402


def test_normalize_filename_removes_unsafe_chars():
    assert normalize_filename('a/b:c*?d"e<f>g|h') == "a_b_c_d_e_f_g_h"


def test_normalize_filename_collapses_underscores_and_trims():
    assert normalize_filename("  a__b  ") == "a_b"


def test_is_youtube_url():
    assert is_youtube_url("https://www.youtube.com/watch?v=abc123")
    assert is_youtube_url("https://youtu.be/abc123")
    assert not is_youtube_url("https://example.com/video.mp4")


def test_get_folder_name_from_url_playlist_title():
    name = get_folder_name_from_url("https://www.youtube.com/playlist?list=PL1", playlist_title="My:Playlist")
    assert name == "My_Playlist"


def test_get_folder_name_from_url_fallback():
    assert get_folder_name_from_url("https://example.com/files/videos/") == "videos"
    assert get_folder_name_from_url("https://example.com/") == "downloads"
