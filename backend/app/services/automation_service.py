import os
import subprocess
import pyautogui

class AutomationService:
    """
    Handles local PC automation tasks for Windows.
    Requires careful permission boundaries.
    """
    
    def __init__(self):
        pass

    def open_application(self, app_name: str) -> str:
        """
        Attempts to open a common application by name.
        """
        # Very basic mapping, a real version would use Windows Registry or Start Menu paths
        app_map = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "explorer": "explorer.exe",
            "browser": "start msedge" # or chrome depending on default
        }
        
        cmd = app_map.get(app_name.lower())
        if cmd:
            try:
                # Use subprocess to launch asynchronously (fire and forget)
                subprocess.Popen(cmd, shell=True)
                return f"Successfully opened {app_name}."
            except Exception as e:
                return f"Failed to open {app_name}: {str(e)}"
        else:
            return f"Application '{app_name}' not found in default mapping."

    def take_screenshot(self, save_path: str = "screenshot.png") -> str:
        """
        Takes a screenshot using pyautogui.
        """
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(save_path)
            return f"Screenshot saved to {save_path}."
        except Exception as e:
            return f"Failed to take screenshot: {str(e)}"

automation_service = AutomationService()
