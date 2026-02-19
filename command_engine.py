
import pyautogui

class CommandEngine:

    # Mapping of gesture IDs to (action_description, handler) so it's easy
    # to extend.  Add new gestures by appending entries here.
    GESTURE_MAP = {
        0: "Volume Up",
        1: "Volume Down",
        2: "Play / Pause (Space)",
        3: "Mute / Unmute",
        4: "Next Track",
        5: "Previous Track",
        6: "Brightness Up",
        7: "Brightness Down",
        8: "Screenshot",
        9: "Switch Window (Alt+Tab)",
        10: "Close Window (Alt+F4)",
        11: "Minimize Window",
        12: "Scroll Up",
        13: "Scroll Down",
        14: "Enter",
        15: "Escape",
    }

    def execute(self, gesture_id):
        # Gesture ID 0: Increase volume
        if gesture_id == 0:
            pyautogui.press("volumeup")
        # Gesture ID 1: Decrease volume
        elif gesture_id == 1:
            pyautogui.press("volumedown")
        # Gesture ID 2: Play / Pause (spacebar)
        elif gesture_id == 2:
            pyautogui.press("space")
        # Gesture ID 3: Mute / Unmute
        elif gesture_id == 3:
            pyautogui.press("volumemute")
        # Gesture ID 4: Next track
        elif gesture_id == 4:
            pyautogui.press("nexttrack")
        # Gesture ID 5: Previous track
        elif gesture_id == 5:
            pyautogui.press("prevtrack")
        # Gesture ID 6: Brightness up (Windows)
        elif gesture_id == 6:
            pyautogui.hotkey("fn", "f7")  # varies by laptop; adjust as needed
        # Gesture ID 7: Brightness down (Windows)
        elif gesture_id == 7:
            pyautogui.hotkey("fn", "f6")  # varies by laptop; adjust as needed
        # Gesture ID 8: Screenshot (Win + PrintScreen)
        elif gesture_id == 8:
            pyautogui.hotkey("win", "printscreen")
        # Gesture ID 9: Switch window (Alt+Tab)
        elif gesture_id == 9:
            pyautogui.hotkey("alt", "tab")
        # Gesture ID 10: Close window (Alt+F4)
        elif gesture_id == 10:
            pyautogui.hotkey("alt", "F4")
        # Gesture ID 11: Minimize window (Win+Down)
        elif gesture_id == 11:
            pyautogui.hotkey("win", "down")
        # Gesture ID 12: Scroll up
        elif gesture_id == 12:
            pyautogui.scroll(3)
        # Gesture ID 13: Scroll down
        elif gesture_id == 13:
            pyautogui.scroll(-3)
        # Gesture ID 14: Enter
        elif gesture_id == 14:
            pyautogui.press("enter")
        # Gesture ID 15: Escape
        elif gesture_id == 15:
            pyautogui.press("escape")
        else:
            return  # unknown gesture — do nothing
