"""
Elite Edge Strength — Desktop Launcher

Double-click this to start the app.
Opens a browser window automatically and runs the server in the background.
Press Ctrl+C in the console or close the window to stop.
"""

import sys
import os
import time
import threading
import webbrowser

# ── Resolve paths FIRST, before any other imports ────────────────────────────
if getattr(sys, 'frozen', False):
    APP_DIR  = os.path.dirname(os.path.abspath(sys.executable))
    BASE_DIR = sys._MEIPASS
else:
    APP_DIR  = os.path.dirname(os.path.abspath(__file__))
    BASE_DIR = APP_DIR

os.chdir(APP_DIR)

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ["EES_APP_DIR"]  = APP_DIR
os.environ["EES_BASE_DIR"] = BASE_DIR

PORT = 8000
URL  = f"http://127.0.0.1:{PORT}"


# ── Desktop shortcut (Windows only, created once) ─────────────────────────────

def create_desktop_shortcut():
    """Create a desktop shortcut to this .exe the first time the app runs."""
    try:
        import winreg  # only exists on Windows
    except ImportError:
        return  # not Windows — skip silently

    exe_path      = os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__)
    shortcut_name = "Elite Edge Strength.lnk"

    # Find the user's Desktop even if it has been moved in Windows settings
    try:
        key     = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                                 r"Software\Microsoft\Windows\CurrentVersion"
                                 r"\Explorer\Shell Folders")
        desktop = winreg.QueryValueEx(key, "Desktop")[0]
        winreg.CloseKey(key)
    except Exception:
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")

    shortcut_path = os.path.join(desktop, shortcut_name)

    # Don't overwrite an existing shortcut
    if os.path.exists(shortcut_path):
        return

    try:
        # pywin32 ships with Python on Windows; use it if available
        import win32com.client
        shell    = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortcut(shortcut_path)
        shortcut.TargetPath       = exe_path
        shortcut.WorkingDirectory = APP_DIR
        shortcut.Description      = "Elite Edge Strength"
        # Use the .exe itself as the icon (shows the first embedded icon)
        shortcut.IconLocation     = f"{exe_path},0"
        shortcut.save()
        print(f"  Shortcut created on Desktop: {shortcut_path}")
    except ImportError:
        # pywin32 not available — fall back to a pure-Python VBScript approach
        vbs = f"""
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{shortcut_path}"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{exe_path}"
oLink.WorkingDirectory = "{APP_DIR}"
oLink.Description = "Elite Edge Strength"
oLink.IconLocation = "{exe_path}, 0"
oLink.Save
"""
        vbs_path = os.path.join(APP_DIR, "_make_shortcut.vbs")
        with open(vbs_path, "w") as f:
            f.write(vbs)
        os.system(f'cscript //nologo "{vbs_path}"')
        try:
            os.remove(vbs_path)
        except Exception:
            pass
        if os.path.exists(shortcut_path):
            print(f"  Shortcut created on Desktop: {shortcut_path}")
    except Exception as e:
        print(f"  (Could not create desktop shortcut: {e})")


# ── Browser opener ────────────────────────────────────────────────────────────

def open_browser():
    """Wait for the server to respond, then open the browser."""
    import urllib.request
    for _ in range(30):
        try:
            urllib.request.urlopen(URL, timeout=1)
            webbrowser.open(URL)
            return
        except Exception:
            time.sleep(0.5)


# ── Server ────────────────────────────────────────────────────────────────────

def run_server():
    import uvicorn
    from main import app
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=PORT,
        reload=False,
        log_level="warning",
    )


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 52)
    print("  Elite Edge Strength")
    print("  Starting server...")
    print(f"  Opening at {URL}")
    print("=" * 52)
    print("  Close this window to shut down the app.")
    print()

    # Create desktop shortcut on first run
    create_desktop_shortcut()

    # Open browser after server is ready
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()

    run_server()
