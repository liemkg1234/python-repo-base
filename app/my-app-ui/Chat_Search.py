import os
import uuid

import streamlit as st
from api.chat_image_search import send_chat_image_message
from api.chat_search import get_examples, send_chat_message

if "random_id" not in st.session_state:
    st.session_state.random_id = str(uuid.uuid4())[:8]

random_id = st.session_state.random_id

st.set_page_config(page_title="AI Chatbot", layout="wide")
st.title("AI Chatbot")

# Sidebar
st.sidebar.header("User Information")
# Images
uploaded_files = st.sidebar.file_uploader(
    "Images",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True,
)
if uploaded_files:
    st.sidebar.write("Images uploaded:")
    cols = st.sidebar.columns(len(uploaded_files))
    for i, f in enumerate(uploaded_files):
        cols[i].image(f, width='stretch')

user_options = ["Test_User_ID", "Other"]
selected = st.sidebar.selectbox("User ID", user_options, index=0)
if selected == "Other":
    user_id = st.sidebar.text_input("Add your User ID", value=f"Test_User_ID_{random_id}")
else:
    user_id = selected

session_id = st.sidebar.text_input("Session ID", value=f"Test_Session_ID_{random_id}")

stream_mode = True

# Examples
st.sidebar.header("Example Questions")
language = st.sidebar.selectbox("Choose your language", ["ko", "vi", "en"], index=1 if os.getenv("ENV") == "local" else 0)

examples = get_examples(language)
if examples and "categories" in examples:
    categories = examples["categories"]

    # Tạo list categories với name
    category_options = [categories[key]["name"] for key in categories.keys()]
    category_keys = list(categories.keys())

    # Selectbox cho category
    selected_category_name = st.sidebar.selectbox(
        "Choose category",
        category_options,
        index=0
    )
    selected_category_key = category_keys[category_options.index(selected_category_name)]
    selected_explanation = categories[selected_category_key]["explanation"]
    st.sidebar.markdown(f"**Explanation:** _{selected_explanation}_")

    # Tìm key tương ứng với category đã chọn
    selected_category_key = None
    if selected_category_name:
        category_index = category_options.index(selected_category_name)
        selected_category_key = category_keys[category_index]

    # Selectbox cho questions
    if selected_category_key:
        questions = categories[selected_category_key]["questions"]
        question_options = questions

        selected_question = st.sidebar.selectbox(
            "Choose your example question",
            question_options,
            index=0
        )
    else:
        selected_question = None

else:
    selected_category_name = st.sidebar.selectbox("Choose category", ["No categories available"])
    selected_question = st.sidebar.selectbox("Choose your example question", ["No examples available"])
    selected_category_name = None if selected_category_name == "No categories available" else selected_category_name
    selected_question = None if selected_question == "No examples available" else selected_question

# Khởi tạo session_state
if 'messages' not in st.session_state:
    st.session_state['messages'] = [
        {"role": "assistant",
         "content": "Hello! How can I assist you today?"}
    ]

# Container để chứa chat history với auto-scroll
chat_container = st.container()

with chat_container:
    # Hiển thị lịch sử chat
    for i, msg in enumerate(st.session_state['messages']):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# Container cố định cho input area
input_container = st.container()

with input_container:
    # Hiển thị câu hỏi mẫu đã chọn và nút gửi
    if selected_question:
        st.info(f"**📝 {selected_question}**")
        col1, col2 = st.columns([1, 6])
        with col1:
            if st.button("🚀 Ask it.", type="primary", key="ask_button"):
                prompt = selected_question
            else:
                prompt = None
        with col2:
            if st.button("❌ Cancel", key="cancel_button"):
                # Clear selection
                if 'random_example_index' in st.session_state:
                    del st.session_state.random_example_index
                st.rerun()
    else:
        prompt = None

    # Chat input - đặt ở cuối để luôn hiển thị
    if not prompt:
        prompt = st.chat_input(placeholder="Your question....")

# Xử lý khi có prompt
if prompt:
    # Hiển thị tin nhắn user ngay lập tức
    with chat_container:
        with st.chat_message("user"):
            st.markdown(prompt)

    # Thêm vào session state
    st.session_state['messages'].append({"role": "user", "content": prompt})

    # Hiển thị bot response
    with chat_container:
        with st.chat_message("assistant"):
            if stream_mode:
                message_placeholder = st.empty()
                full_response = ""

                try:
                    if uploaded_files:
                        response_generator = send_chat_image_message(
                            image_files=uploaded_files,
                            messages=st.session_state["messages"],
                            session_id=session_id,
                            user_id=user_id,
                            stream=True,
                        )
                    else:
                        response_generator = send_chat_message(
                            messages=st.session_state["messages"],
                            session_id=session_id,
                            user_id=user_id,
                            stream=True,
                        )

                    for chunk in response_generator:
                        full_response += chunk
                        message_placeholder.markdown(full_response + "▌", unsafe_allow_html=True)

                    message_placeholder.markdown(full_response, unsafe_allow_html=True)
                    bot_reply = full_response

                except Exception as e:
                    error_msg = f"Error when streaming: {e}"
                    message_placeholder.markdown(error_msg, unsafe_allow_html=True)
                    bot_reply = error_msg

            else:
                with st.spinner("Thinking..."):
                    if uploaded_files:
                        bot_reply = send_chat_image_message(
                            image_files=uploaded_files,
                            messages=st.session_state["messages"],
                            session_id=session_id,
                            user_id=user_id,
                            stream=False
                        )
                    else:
                        bot_reply = send_chat_message(
                            messages=st.session_state["messages"],
                            session_id=session_id,
                            user_id=user_id,
                            stream=False
                        )
                st.markdown(bot_reply)

    # Thêm phản hồi bot vào session state
    st.session_state['messages'].append({"role": "assistant", "content": bot_reply})

    # Clear the selected example sau khi gửi
    if 'random_example_index' in st.session_state:
        del st.session_state.random_example_index

# CSS để cải thiện giao diện và auto-scroll
st.markdown("""
<style>
    /* Đảm bảo chat container có thể scroll */
    .main .block-container {
        padding-bottom: 150px;
    }

    /* Style cho input area */
    .stChatInput {
        position: sticky;
        bottom: 0;
        background: white;
        z-index: 1000;
    }

    /* Auto scroll to bottom */
    div[data-testid="stChatMessage"]:last-child {
        scroll-margin-bottom: 100px;
    }
</style>

<script>
// Auto scroll to bottom when new message is added
function scrollToBottom() {
    const chatMessages = document.querySelectorAll('div[data-testid="stChatMessage"]');
    if (chatMessages.length > 0) {
        const lastMessage = chatMessages[chatMessages.length - 1];
        lastMessage.scrollIntoView({ behavior: 'smooth', block: 'end' });
    }
}

// Observer để theo dõi khi có tin nhắn mới
const observer = new MutationObserver(function(mutations) {
    mutations.forEach(function(mutation) {
        if (mutation.type === 'childList') {
            setTimeout(scrollToBottom, 100);
        }
    });
});

// Bắt đầu observe
const chatContainer = document.querySelector('.main');
if (chatContainer) {
    observer.observe(chatContainer, { childList: true, subtree: true });
}

// Scroll to bottom khi trang load
setTimeout(scrollToBottom, 500);
</script>
""", unsafe_allow_html=True)
