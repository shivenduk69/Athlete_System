import subprocess
import os

def build_executable():
    print("Starting build process...")
    try:
        # We use --windowed to prevent the console window from appearing when the GUI runs
        # We use --noconfirm to overwrite existing builds without asking
        subprocess.run([
            "pyinstaller", 
            "--noconfirm",
            "--onefile",
            "--windowed",
            "--name", "AthleteSystem",
            "main.py"
        ], check=True)
        print("\nBuild Completed Successfully!")
        print("You can find your executable in the 'dist' folder.")
    except Exception as e:
        print(f"Error during build: {e}")

if __name__ == "__main__":
    build_executable()
