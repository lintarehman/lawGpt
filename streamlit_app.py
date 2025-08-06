# streamlit_ui/streamlit_app.py


import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from streamlit_ui.home import show_home  
from streamlit_ui.chat_ui import show_chat_ui  

import streamlit as st
def main():
    # Initialize session states
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "user_id" not in st.session_state:
        st.session_state["user_id"] = None

    if st.session_state["logged_in"]:
        show_chat_ui()
    else:
        show_home()

if __name__ == "__main__":
    main()


