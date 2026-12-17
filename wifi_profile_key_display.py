import os
import subprocess


def main():
    if os.name != "nt":
        print("This example uses Windows netsh and only runs on Windows.")
        return

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "profiles"],
            check=True,
            capture_output=True,
            text=True,
            errors="replace",
        )
    except (OSError, subprocess.CalledProcessError):
        print("Could not retrieve saved Wi-Fi profile names.")
        return

    profiles = []
    for line in result.stdout.splitlines():
        if "All User Profile" in line and ":" in line:
            profiles.append(line.split(":", 1)[1].strip())

    if not profiles:
        print("No saved Wi-Fi profiles were found.")
        return

    for index, profile in enumerate(profiles, start=1):
        print(f"[{index}] {profile}")
    try:
        choice = int(input("Choose a profile number: ").strip())
    except ValueError:
        print("Please enter a whole-number selection.")
        return
    if not 1 <= choice <= len(profiles):
        print("Selection is outside the displayed range.")
        return

    print(f"Selected profile: {profiles[choice - 1]}")
    print("Saved Wi-Fi passwords are not displayed by this script.")


if __name__ == "__main__":
    main()
