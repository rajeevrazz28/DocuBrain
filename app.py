import streamlit as st
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
from langchain.chat_models import ChatOpenAI
from dotenv import load_dotenv
import os

from htmlTemplates import css, bot_template, user_template, file_uploader_template

# --- Load environment variables (for OpenAI key) ---
load_dotenv()

# --- Custom rephrase prompt ---
CUSTOM_QUESTION_PROMPT = PromptTemplate.from_template("""
Given the following conversation and a follow-up question, rephrase the follow-up question to be a standalone question, in its original language.
Chat History:
{chat_history}
Follow Up Input: {question}
Standalone question:
""")


# --- Cached functions ---
@st.cache_data
def get_pdf_text(docs):
    """Extract text from multiple uploaded PDF files."""
    text = ""
    for pdf in docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text


@st.cache_data
def get_chunks(raw_text):
    """Split text into manageable chunks."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return text_splitter.split_text(raw_text)


@st.cache_resource
def get_vectorstore(chunks):
    """Generate vector embeddings and store in FAISS."""
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'}
    )
    vectorstore = FAISS.from_texts(texts=chunks, embedding=embeddings)
    return vectorstore


def get_conversation_chain(vectorstore):
    """Build a conversational retrieval chain."""
    llm = ChatOpenAI(
        temperature=0.2,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    memory = ConversationBufferMemory(
        memory_key='chat_history',
        return_messages=True,
        output_key='answer'
    )
    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        condense_question_prompt=CUSTOM_QUESTION_PROMPT,
        memory=memory
    )


def handle_question(question):
    """Handle user question and update chat history."""
    response = st.session_state.conversation({'question': question})
    st.session_state.chat_history = response["chat_history"]
    # Mark that we should clear the text field
    st.session_state.clear_input = True
    st.experimental_rerun()


def main():
    st.set_page_config(page_title="Chat with your PDFs", page_icon="📚", layout="wide")
    st.write(css, unsafe_allow_html=True)

    st.header("💬 Chat with your PDFs")
    st.markdown("Upload, process, and chat with your documents effortlessly.")
    st.markdown("---")

    # --- Initialize session state ---
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "saved_chats" not in st.session_state:
        st.session_state.saved_chats = []
    if "clear_input" not in st.session_state:
        st.session_state.clear_input = False

    # --- Sidebar ---
    with st.sidebar:
        st.subheader("📄 Your Documents")
        st.markdown(file_uploader_template, unsafe_allow_html=True)
        docs = st.file_uploader("Upload PDF files", accept_multiple_files=True, type=['pdf'])

        if st.button("⚙️ Process"):
            if docs:
                progress_bar = st.progress(0)
                with st.spinner("Processing your documents..."):
                    raw_text = get_pdf_text(docs)
                    progress_bar.progress(30)
                    chunks = get_chunks(raw_text)
                    progress_bar.progress(60)
                    vectorstore = get_vectorstore(chunks)
                    progress_bar.progress(90)
                    st.session_state.conversation = get_conversation_chain(vectorstore)
                    st.session_state.chat_history = []
                    progress_bar.progress(100)
                    st.success("✅ Processing complete!")
            else:
                st.warning("Please upload at least one PDF.")

        if st.button("🆕 New Chat"):
            if st.session_state.chat_history:
                st.session_state.saved_chats.append(st.session_state.chat_history)
            st.session_state.conversation = None
            st.session_state.chat_history = []

        st.subheader("💾 Saved Chats")
        for i, chat in enumerate(st.session_state.saved_chats):
            if st.button(f"Chat {i+1}"):
                st.session_state.chat_history = chat

    # --- Chat Display ---
    chat_container = st.container()
    with chat_container:
        for i, msg in enumerate(st.session_state.chat_history):
            template = user_template if i % 2 == 0 else bot_template
            st.write(template.replace("{{MSG}}", msg.content), unsafe_allow_html=True)

    # --- Question Input ---
    default_value = "" if st.session_state.clear_input else st.session_state.get("question_input", "")
    if st.session_state.clear_input:
        st.session_state.clear_input = False

    question = st.text_input("Type your question here...", key="question_input", value=default_value)

    if question:
        if st.session_state.conversation:
            handle_question(question)
        else:
            st.warning("Please process documents first.")

    st.markdown("---")
    st.caption("Made with ❤️ using LangChain, Streamlit, and OpenAI.")


if __name__ == '__main__':
    main()
