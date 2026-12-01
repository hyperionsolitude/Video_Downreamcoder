import sys
import types

# Mock streamlit for tests that import app modules.
if "streamlit" not in sys.modules:
    st = types.ModuleType("streamlit")
    st.session_state = {}
    sys.modules["streamlit"] = st
