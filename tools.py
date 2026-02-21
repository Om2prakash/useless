# tools.py
import os
import subprocess
import platform
import psutil

def open_app(app_name):
    try:
        if platform.system() == "Windows":
            subprocess.Popen(app_name)
        else:
            subprocess.Popen([app_name])
        return f"{app_name} opened successfully."
    except:
        return f"Could not open {app_name}."

def create_folder(folder_name):
    try:
        os.makedirs(folder_name, exist_ok=True)
        return f"Folder '{folder_name}' created."
    except Exception as e:
        return f"Error creating folder: {e}"

def create_file(file_name):
    try:
        with open(file_name, "w") as f:
            f.write("")
        return f"File '{file_name}' created."
    except Exception as e:
        return f"Error creating file: {e}"

def system_info():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    return f"CPU Usage: {cpu}% | RAM Usage: {ram}%"

def shutdown():
    if platform.system() == "Windows":
        os.system("shutdown /s /t 1")
    else:
        os.system("shutdown now")
    return "Shutting down system..."

def restart():
    if platform.system() == "Windows":
        os.system("shutdown /r /t 1")
    else:
        os.system("reboot")
    return "Restarting system..."