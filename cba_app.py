import streamlit as st
import importlib.util
import pathlib
import sys

def load_module_from_file(name, filepath):
    spec = importlib.util.spec_from_file_location(name, filepath)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module {name} from {filepath}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

base = pathlib.Path(__file__).parent
admin_mod = load_module_from_file("cba_admin", str(base / "1_admin.py"))
player_mod = load_module_from_file("cba_player", str(base / "2_player.py"))

show_admin_page = admin_mod.show_admin_page
show_player_page = player_mod.show_player_page

st.set_page_config(page_title="Code Battle Arena", layout="centered")

st.sidebar.title("🏠 Navigation")
page = st.sidebar.radio("Select a page", ["Home", "Admin Page", "Player Page"])

if page == "Home":
    st.title("💻 Welcome to Code Battle Arena")
    st.write("This is the main entry of our online coding competition website.")
    st.info("Use the sidebar to navigate:\n\n- Admin Page → to create or start the competition\n- Player Page → to join and participate in the challenge")

elif page == "Admin Page":
    show_admin_page()

elif page == "Player Page":
    show_player_page()