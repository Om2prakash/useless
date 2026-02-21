# agent.py
from tools import open_app, create_folder, create_file, system_info, shutdown, restart
from ai_client import ask_local_ai
from config import USE_LOCAL_AI

def process_command(user_input):
    text = user_input.lower()

    # Basic command rules (Offline)
    if text.startswith("open "):
        app = text.replace("open ", "").strip()
        return open_app(app)

    if text.startswith("create folder "):
        name = text.replace("create folder ", "").strip()
        return create_folder(name)

    if text.startswith("create file "):
        name = text.replace("create file ", "").strip()
        return create_file(name)

    if "system info" in text:
        return system_info()

    if "shutdown" in text:
        return shutdown()

    if "restart" in text:
        return restart()

    # Agar command match nahi hui, AI se pooch lo
    if USE_LOCAL_AI:
        return ask_local_ai(user_input)
    else:
        return "Command not recognized and AI disabled."