import os
from pathlib import Path

import requests
import streamlit as st


ASSETS_PATH = Path(__file__).resolve().parent.parent / "assets"
DEFAULT_API_URL = os.getenv("RAG_API_URL", "http://127.0.0.1:8002/ask")


st.set_page_config(
    page_title="Rabbit RAG",
    page_icon=":rabbit:",
    layout="wide",
)


st.markdown(
    """
    <style>
        .main .block-container {
            max-width: 980px;
            padding-top: 2rem;
        }
        .rabbit-header {
            border-bottom: 1px solid #d8ddd2;
            margin-bottom: 1.25rem;
            padding-bottom: 1rem;
        }
        .rabbit-kicker {
            color: #56705b;
            font-size: 0.85rem;
            font-weight: 700;
            letter-spacing: 0;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
        }
        .rabbit-title {
            color: #1f2a22;
            font-size: 2.5rem;
            font-weight: 750;
            line-height: 1.05;
            margin: 0;
        }
        .rabbit-subtitle {
            color: #4e5b51;
            font-size: 1rem;
            line-height: 1.55;
            margin-top: 0.75rem;
            max-width: 720px;
        }
        .source-line {
            color: #526258;
            font-size: 0.92rem;
            margin-top: 0.75rem;
        }
        div.stButton > button {
            border-radius: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def ask_api(api_url: str, prompt: str, timeout: int) -> dict[str, str]:
    response = requests.post(api_url, json={"prompt": prompt}, timeout=timeout)
    response.raise_for_status()
    return response.json()


def render_image_strip() -> None:
    image_paths = [
        ASSETS_PATH / "dwarf_hotot.png",
        ASSETS_PATH / "holland_lop.png",
        ASSETS_PATH / "netherland_dwarf.png",
        ASSETS_PATH / "dwarf_rabbit.png",
    ]
    existing_images = [path for path in image_paths if path.exists()]
    if not existing_images:
        return

    cols = st.columns(len(existing_images))
    for col, image_path in zip(cols, existing_images):
        col.image(str(image_path), use_container_width=True)


def render_answer(message: dict[str, str]) -> None:
    st.markdown(message.get("answer", "I don't know"))

    file_name = message.get("file_name")
    file_path = message.get("file_path")
    if file_name or file_path:
        with st.expander("Source"):
            if file_name:
                st.write(f"File name: {file_name}")
            if file_path:
                st.write(f"File path: {file_path}")


with st.sidebar:
    st.header("API")
    api_url = st.text_input("Endpoint", value=DEFAULT_API_URL)
    timeout = st.slider("Timeout", min_value=5, max_value=60, value=30, step=5)

    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.markdown(
    """
    <div class="rabbit-header">
        <div class="rabbit-kicker">Rabbit knowledge base</div>
        <h1 class="rabbit-title">Ask about rabbit breeds.</h1>
        <p class="rabbit-subtitle">
            Send a question to the FastAPI RAG service and get an answer with the source file used by the model.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

render_image_strip()

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.info("Try: What makes a Holland Lop different from a Netherland Dwarf?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            render_answer(message)
        else:
            st.markdown(message["content"])

prompt = st.chat_input("Ask a rabbit question")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching the rabbit knowledge base..."):
            try:
                data = ask_api(api_url=api_url, prompt=prompt, timeout=timeout)
            except requests.exceptions.ConnectionError:
                st.error(
                    "Could not connect to the API. Start it with: "
                    "`uvicorn api:app --reload --port 8002`"
                )
            except requests.exceptions.Timeout:
                st.error(
                    "The API request timed out. Try a shorter question or increase the timeout."
                )
            except requests.exceptions.HTTPError as exc:
                st.error(f"The API returned an error: {exc.response.status_code}")
                with st.expander("Details"):
                    st.code(exc.response.text)
            except requests.exceptions.RequestException as exc:
                st.error(f"Request failed: {exc}")
            else:
                assistant_message = {
                    "role": "assistant",
                    "answer": data.get("answer", "I don't know"),
                    "file_name": data.get("file_name", ""),
                    "file_path": data.get("file_path", ""),
                }
                render_answer(assistant_message)
                st.session_state.messages.append(assistant_message)
