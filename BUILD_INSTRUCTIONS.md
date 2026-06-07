# Building Elite Edge Strength as a Desktop App

## What You Get

After building, you get a folder called `dist/EliteEdgeStrength/` containing
`EliteEdgeStrength.exe` (on Windows). Double-click it and the app opens in
your browser automatically. No Python, no command prompt knowledge needed.

---

## One-Time Setup (Do This on Your Windows Machine)

Open Command Prompt and run:

```
pip install pyinstaller
```

---

## Building the .exe

1. Open Command Prompt
2. Navigate to your workout_app folder:
   ```
   cd C:\path\to\workout_app
   ```
3. Run the build:
   ```
   pyinstaller elite_edge.spec
   ```
4. Wait 2–3 minutes while it packages everything
5. Find your app at:
   ```
   dist\EliteEdgeStrength\EliteEdgeStrength.exe
   ```

---

## Distributing to Others

Give them the entire `dist\EliteEdgeStrength\` **folder** — not just the .exe.
The folder contains everything the app needs to run.

They can put this folder anywhere on their computer and double-click
`EliteEdgeStrength.exe` to launch.

**Each computer gets its own separate database** — athlete data is stored in
the `data\` folder inside the app folder on that machine.

---

## What Happens When Someone Opens It

1. A small console window opens showing "Starting server..."
2. Their default browser opens automatically to `http://127.0.0.1:8000`
3. The Elite Edge Strength login screen appears
4. They close the console window (or press Ctrl+C) to shut down

---

## Adding an Icon (Optional)

To give the .exe a custom icon:
1. Convert `static/logo.png` to `static/logo.ico` using a free converter
   like https://convertio.co/png-ico/
2. In `elite_edge.spec`, uncomment this line:
   ```
   # icon='static/logo.ico',
   ```
   Change to:
   ```
   icon='static/logo.ico',
   ```
3. Rebuild with `pyinstaller elite_edge.spec`

---

## Updating the App

When you get a new version from Claude:
1. Replace the files in your `workout_app` folder
2. Run `pyinstaller elite_edge.spec` again
3. Distribute the new `dist\EliteEdgeStrength\` folder

The database file in `data\` is NOT replaced — athlete data is preserved.
