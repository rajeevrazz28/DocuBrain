css = """
<style>
    body {
        background-color: #f8f9fa;
        font-family: 'Inter', sans-serif;
    }

    /* Chat Container */
    .chat-container {
        max-width: 900px;
        margin: 0 auto;
        padding: 1rem;
        border-radius: 1rem;
        background: #ffffff;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08);
        overflow-y: auto;
        height: 75vh;
    }

    /* Message Bubbles */
    .chat-message {
        display: flex;
        align-items: flex-start;
        margin-bottom: 1rem;
        animation: fadeIn 0.3s ease-in-out;
    }

    .chat-message.user {
        justify-content: flex-end;
    }

    .chat-message.user .message {
        background-color: #DCF8C6;
        border-radius: 1rem 1rem 0 1rem;
        color: #333;
        text-align: right;
    }

    .chat-message.bot .message {
        background-color: #F1F0F0;
        border-radius: 1rem 1rem 1rem 0;
        color: #333;
    }

    .chat-message .avatar {
        width: 45px;
        height: 45px;
        border-radius: 50%;
        margin: 0 10px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
        object-fit: cover;
    }

    .chat-message .message {
        max-width: 70%;
        padding: 0.9rem 1.1rem;
        font-size: 1rem;
        line-height: 1.5;
        background: #f7f7f7;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Scrollbar */
    .chat-container::-webkit-scrollbar {
        width: 8px;
    }
    .chat-container::-webkit-scrollbar-thumb {
        background: #bbb;
        border-radius: 4px;
    }
    .chat-container::-webkit-scrollbar-thumb:hover {
        background: #999;
    }

    /* Input Styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 1px solid #ddd;
        padding: 0.75rem;
        font-size: 1rem;
    }

    .stTextInput > div > div > input:focus {
        border-color: #6c63ff;
        box-shadow: 0 0 0 2px rgba(108, 99, 255, 0.2);
    }

    /* File Uploader */
    .file-uploader {
        border: 2px dashed #ddd;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        cursor: pointer;
        transition: background-color 0.3s, border-color 0.3s;
    }

    .file-uploader:hover {
        background-color: #f0f0f0;
        border-color: #6c63ff;
    }

    .file-uploader-icon {
        font-size: 3rem;
        color: #6c63ff;
    }

    .file-uploader-text {
        margin-top: 1rem;
        font-size: 1.1rem;
        color: #555;
    }

</style>
"""

bot_template = """
<div class="chat-message bot">
    <img class="avatar" src="https://cdn-icons-png.flaticon.com/512/4712/4712109.png" alt="Bot Avatar">
    <div class="message">{{MSG}}</div>
</div>
"""

user_template = """
<div class="chat-message user">
    <div class="message">{{MSG}}</div>
    <img class="avatar" src="https://cdn-icons-png.flaticon.com/512/847/847969.png" alt="User Avatar">
</div>
"""

file_uploader_template = """
<div class="file-uploader">
    <div class="file-uploader-icon">📤</div>
    <div class="file-uploader-text">Drag and drop files here or click to upload</div>
</div>
"""
