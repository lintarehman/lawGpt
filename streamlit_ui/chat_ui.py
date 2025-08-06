# # # streamlit_ui/streamlit_app.py

# # import streamlit as st
# # import requests

# # st.set_page_config(page_title="LawGPT", layout="centered")
# # st.title("📄 LawGPT Petition Generator")

# # query = st.text_area("Enter your legal query or petition request:")

# # if st.button("Generate"):
# #     if query.strip() == "":
# #         st.warning("Please enter a query.")
# #     else:
# #         try:
# #             response = requests.get("http://127.0.0.1:8000/lawgpt/", params={"query": query})
# #             if response.status_code == 200:
# #                 data = response.json()
# #                 st.subheader("🧾 Drafted Petition:")
# #                 st.markdown(data["response"], unsafe_allow_html=True)
# #             else:
# #                 st.error(f"Error: {response.status_code}")
# #         except Exception as e:
# #             st.error(f"Something went wrong: {e}")



# # import streamlit as st
# # import requests

# # API_URL = "http://127.0.0.1:8000"  # FastAPI must be running here

# # st.set_page_config(page_title="LawGPT", layout="centered")
# # st.title("📄 LawGPT Petition Generator")

# # # --------------------------
# # # Session State Initialization
# # # --------------------------
# # if "access_token" not in st.session_state:
# #     st.session_state.access_token = None
# # if "email" not in st.session_state:
# #     st.session_state.email = None

# # # --------------------------
# # # Logout Function
# # # --------------------------
# # def logout():
# #     st.session_state.access_token = None
# #     st.session_state.email = None
# #     st.success("✅ Logged out successfully.")

# # # --------------------------
# # # Show Register Form
# # # --------------------------
# # with st.expander("📋 Register", expanded=False):
# #     with st.form("register_form"):
# #         reg_email = st.text_input("Email", key="reg_email")
# #         reg_password = st.text_input("Password", type="password", key="reg_password")
# #         register_submit = st.form_submit_button("Register")

# #         if register_submit:
# #             res = requests.post(f"{API_URL}/register", json={
# #                 "email": reg_email,
# #                 "password": reg_password
# #             })
# #             if res.status_code == 200:
# #                 st.success("🎉 Registration successful! Please login below.")
# #             else:
# #                 st.error(res.json().get("detail", "Registration failed."))

# # # --------------------------
# # # Show Login Form (only if not logged in)
# # # --------------------------
# # if not st.session_state.access_token:
# #     with st.form("login_form"):
# #         email = st.text_input("Email")
# #         password = st.text_input("Password", type="password")
# #         login_submit = st.form_submit_button("Login")

# #         if login_submit:
# #             res = requests.post(f"{API_URL}/login", json={
# #                 "email": email,
# #                 "password": password
# #             })
# #             if res.status_code == 200:
# #                 st.session_state.access_token = res.json()["access_token"]
# #                 st.session_state.email = email
# #                 st.success("🔐 Login successful!")
# #                 st.rerun()  # 🔁 Force rerun to show main UI
# #             else:
# #                 st.error(res.json().get("detail", "Login failed."))

# # # --------------------------
# # # Main App Interface (after login)
# # # --------------------------
# # if st.session_state.access_token:
# #     st.markdown(f"✅ Logged in as `{st.session_state.email}`")
# #     if st.button("Logout"):
# #         logout()
# #         st.rerun()  # 🔁 Refresh page to show login again

# #     st.markdown("### 💬 Enter your legal question or petition request:")
# #     query = st.text_area("")

# #     if st.button("Generate Response"):
# #         if query.strip() == "":
# #             st.warning("⚠️ Please enter a query first.")
# #         else:
# #             try:
# #                 res = requests.get(f"{API_URL}/lawgpt/", params={"query": query})
# #                 if res.status_code == 200:
# #                     st.subheader("🧾 Response:")
# #                     st.markdown(res.json()["response"], unsafe_allow_html=True)
# #                 else:
# #                     st.error(f"❌ Error: {res.status_code} - {res.text}")
# #             except Exception as e:
# #                 st.error(f"🚫 Something went wrong: {e}")
# # else:
# #     st.info("🔒 Please log in to use LawGPT.")






# import streamlit as st
# import requests

# API_URL = "http://127.0.0.1:8000"  # FastAPI must be running

# st.set_page_config(page_title="LawGPT", layout="centered")
# st.title("📄 LawGPT Petition Generator")

# # --------------------------
# # Session State Initialization
# # --------------------------
# if "access_token" not in st.session_state:
#     st.session_state.access_token = None
# if "email" not in st.session_state:
#     st.session_state.email = None
# if "chat_id" not in st.session_state:
#     st.session_state.chat_id = None
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # --------------------------
# # Logout Function
# # --------------------------
# def logout():
#     st.session_state.access_token = None
#     st.session_state.email = None
#     st.session_state.chat_id = None
#     st.session_state.chat_history = []
#     st.success("✅ Logged out successfully.")

# # --------------------------
# # Show Register Form
# # --------------------------
# with st.expander("📋 Register", expanded=False):
#     with st.form("register_form"):
#         reg_email = st.text_input("Email", key="reg_email")
#         reg_password = st.text_input("Password", type="password", key="reg_password")
#         register_submit = st.form_submit_button("Register")

#         if register_submit:
#             res = requests.post(f"{API_URL}/register", json={
#                 "email": reg_email,
#                 "password": reg_password
#             })
#             if res.status_code == 200:
#                 st.success("🎉 Registration successful! Please login below.")
#             else:
#                 st.error(res.json().get("detail", "Registration failed."))

# # --------------------------
# # Login Form
# # --------------------------
# if not st.session_state.access_token:
#     with st.form("login_form"):
#         email = st.text_input("Email")
#         password = st.text_input("Password", type="password")
#         login_submit = st.form_submit_button("Login")

#         if login_submit:
#             res = requests.post(f"{API_URL}/login", json={
#                 "email": email,
#                 "password": password
#             })
#             if res.status_code == 200:
#                 st.session_state.access_token = res.json()["access_token"]
#                 st.session_state.email = email
#                 st.success("🔐 Login successful!")
#                 st.rerun()
#             else:
#                 st.error(res.json().get("detail", "Login failed."))

# # --------------------------
# # Main Chat Interface
# # --------------------------
# if st.session_state.access_token:
#     st.markdown(f"✅ Logged in as `{st.session_state.email}`")
#     col1, col2 = st.columns([1, 2])
#     with col1:
#         if st.button("🚪 Logout"):
#             logout()
#             st.rerun()
#     with col2:
#         if st.button("➕ Start New Chat"):
#             # Request a new chat_id from FastAPI
#             headers = {"Authorization": f"Bearer {st.session_state.access_token}"}
#             res = requests.post(f"{API_URL}/memory/chat/create", json={"title": "Untitled Chat"}, headers=headers)


#             if res.status_code == 200:
#                 st.session_state.chat_id = res.json()["chat_id"]
#                 st.session_state.chat_history = []
#                 st.success("🆕 New chat started!")
#             else:
#                 st.error("❌ Failed to create new chat.")

#     # Ensure a chat is initialized
#     if st.session_state.chat_id:
#         st.markdown("### 💬 Your conversation:")
#         for q, a in st.session_state.chat_history:
#             st.markdown(f"**You:** {q}")
#             st.markdown(f"**LawGPT:** {a}", unsafe_allow_html=True)

#         query = st.text_area("Ask LawGPT", key="current_input")

#         if st.button("💡 Ask"):
#             if query.strip() == "":
#                 st.warning("⚠️ Please enter a query.")
#             else:
#                 try:
#                     headers = {"Authorization": f"Bearer {st.session_state.access_token}"}
#                     res = requests.get(
#                         f"{API_URL}/lawgpt/",
#                         params={
#                             "query": query,
#                             "chat_id": st.session_state.chat_id
#                         },
#                         headers=headers
#                     )
#                     if res.status_code == 200:
#                         answer = res.json()["response"]
#                         st.session_state.chat_history.append((query, answer))
#                         st.experimental_rerun()  # Rerun to show updated conversation
#                     else:
#                         st.error(f"❌ Error: {res.status_code} - {res.text}")
#                 except Exception as e:
#                     st.error(f"🚫 Something went wrong: {e}")
#     else:
#         st.info("ℹ️ Click 'Start New Chat' to begin.")
# else:
#     st.info("🔒 Please log in to use LawGPT.")



                                                 #PERFECTOOOOOOOOOOO

# import streamlit as st
# from datetime import datetime
# from app.memory.chat_memory import (
#     create_chat_session,
#     list_user_chats,
#     get_chat_history,
#     add_message
# )
# from app.langGraph_logic.run_graph import run_workflow


# def get_user_id():
#     return st.session_state.get("user_id", "default_user")


# def initialize_sidebar(user_id: str):
#     st.sidebar.title("📁 Your Chats")

#     # Fetch and sort user's chats by time
#     chats = list_user_chats(user_id)
#     chats = sorted(chats, key=lambda x: x["created_at"], reverse=True)

#     # Button to create new chat
#     if st.sidebar.button("➕ New Chat"):
#         new_chat_id = create_chat_session(user_id)
#         st.session_state["selected_chat_id"] = new_chat_id
#         st.rerun()


#     selected_chat_id = None

#     # Display chat selection
#     if chats:
#         chat_titles = [
#             f"{chat['title']} ({chat['created_at'].strftime('%Y-%m-%d %H:%M')})"
#             for chat in chats
#         ]
#         chat_ids = [chat["chat_id"] for chat in chats]

#         selected_idx = st.sidebar.selectbox("📂 Select a chat", options=range(len(chat_ids)),
#                                             format_func=lambda i: chat_titles[i])
#         selected_chat_id = chat_ids[selected_idx]
#         st.session_state["selected_chat_id"] = selected_chat_id

#     return selected_chat_id


# def show_chat_ui():
#     st.set_page_config(page_title="⚖️ LawGPT", layout="wide")
#     st.title("⚖️ LawGPT Legal Chat Assistant")

#     user_id = get_user_id()
#     chat_id = initialize_sidebar(user_id)

#     if chat_id:
#         chat_history = get_chat_history(user_id, chat_id)
#         for message in chat_history:
#             with st.chat_message(message["role"]):
#                 st.markdown(message["content"])
#     else:
#         st.info("Start a new chat to begin.")
#         chat_history = []

#     # User input field
#     user_input = st.chat_input("Ask a legal question or request a petition...")
#     if user_input and chat_id:
#         # Show user message immediately
#         with st.chat_message("user"):
#             st.markdown(user_input)

#         # Save user message
#         add_message(user_id=user_id, chat_id=chat_id, role="user", content=user_input)

#         # Get GPT response
#         response = run_workflow(user_input=user_input, user_id=user_id, chat_id=chat_id)

#         # Display assistant message
#         with st.chat_message("assistant"):
#             st.markdown(response)

#         # Save assistant response
#         add_message(user_id=user_id, chat_id=chat_id, role="assistant", content=response)



import streamlit as st
from datetime import datetime
from app.memory.chat_memory import (
    create_chat_session,
    list_user_chats,
    get_chat_history,
    add_message
)
from app.langGraph_logic.run_graph import run_workflow


def get_user_id():
    return st.session_state.get("user_id", "default_user")


def initialize_sidebar(user_id: str):
    st.sidebar.title("📁 Your Chats")

    # Fetch and sort user's chats by time
    chats = list_user_chats(user_id)
    chats = sorted(chats, key=lambda x: x["created_at"], reverse=True)

    # Button to create new chat
    if st.sidebar.button("➕ New Chat"):
        new_chat_id = create_chat_session(user_id)
        st.session_state["selected_chat_id"] = new_chat_id
        st.rerun()

    selected_chat_id = None

    if chats:
        chat_titles = [
            f"{chat['title']} ({chat['created_at'].strftime('%Y-%m-%d %H:%M')})"
            for chat in chats
        ]
        chat_ids = [chat["chat_id"] for chat in chats]

        selected_idx = st.sidebar.selectbox("📂 Select a chat", options=range(len(chat_ids)),
                                            format_func=lambda i: chat_titles[i])
        selected_chat_id = chat_ids[selected_idx]
        st.session_state["selected_chat_id"] = selected_chat_id

    return selected_chat_id


def show_chat_ui():
    st.set_page_config(page_title="⚖️ LawGPT", layout="wide")
    st.title("⚖️ LawGPT Legal Chat Assistant")

    user_id = get_user_id()
    chat_id = initialize_sidebar(user_id)

    # Display previous messages
    if chat_id:
        chat_history = get_chat_history(user_id, chat_id)
        for message in chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    else:
        st.info("Start a new chat to begin.")
        chat_history = []

    # Chat input
    user_input = st.chat_input("Ask a legal question or request a petition...")

    if user_input and chat_id:
        # Show the user's message immediately
        with st.chat_message("user"):
            st.markdown(user_input)

        # Save user message to DB
        add_message(user_id=user_id, chat_id=chat_id, role="user", content=user_input)

        # Generate assistant reply
        response = run_workflow(user_input=user_input, user_id=user_id, chat_id=chat_id)

        # Show assistant reply immediately
        with st.chat_message("assistant"):
            st.markdown(response)

        # Save assistant reply to DB
        add_message(user_id=user_id, chat_id=chat_id, role="assistant", content=response)

        # Optional: st.rerun() if you want refreshed context
        # But not strictly needed since we already displayed both messages
