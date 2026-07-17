import webbrowser
import time

morning = [
    "https://mail.google.com",
    "https://calendar.google.com",
    "https://github.com",
    "https://chatgpt.com",
    "https://youtube.com"
]

print("=== Morning check up ===")

for site in morning:
    print(f"Opening {site}")
    webbrowser.open(site)
    time.sleep(2)

print("Done!")