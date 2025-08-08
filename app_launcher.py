import subprocess
import os

def launch_app(app_name):
    apps = {
        "notepad": "notepad.exe",
        "chrome" : r"C:\Users\Public\Desktop\Google Chrome.lnk",
        "spotify" : r"C:\Users\admin\OneDrive\Desktop\Spotify.lnk",
        "vscode" : r"C:\Users\admin\appdata\local\programs\microsoft vs code"
    }

    for name , path in apps.items():
        if name in app_name.lower():
            if os.path.exists(path):
                subprocess.Popen(f'"{path}"' , shell=True)
                return f"Opening {name}"

            else:
                return f"Path for {name} not found"
    
            return "Application not found"