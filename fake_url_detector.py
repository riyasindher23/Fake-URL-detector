import sqlite3
import re
from datetime import datetime

# Database banana
conn = sqlite3.connect('url_log.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS logs
             (id INTEGER PRIMARY KEY, url TEXT, result TEXT, time TEXT)''')

def check_url(url):
    fake_keywords = ['login', 'verify', 'secure', 'account', 'bank', 'free', 'prize']
    suspicious = ['@', '-', '_']
    
    url = url.lower()
    
    # Check karna
    if any(word in url for word in fake_keywords):
        return "FAKE / Phishing URL"
    elif url.count('.') > 3:
        return "FAKE / Suspicious URL"
    elif any(char in url for char in suspicious):
        return "SUSPICIOUS URL"
    else:
        return "SAFE URL"

def save_log(url, result):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO logs (url, result, time) VALUES (?, ?, ?)", (url, result, time))
    conn.commit()

# Main Program
print("===== FAKE URL DETECTOR =====")
while True:
    url = input("\nEnter URL to check or type 'exit': ")
    if url.lower() == 'exit':
        break
    
    result = check_url(url)
    print(f"Result: {result}")
    save_log(url, result)

print("Logs saved in database.")
conn.close()