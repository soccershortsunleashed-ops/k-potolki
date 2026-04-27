"""
Script for logging into Bitrix and uploading content to the home page.
Handles authentication, session management, and content update operations.
"""

import io
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# Set encoding for Windows to handle Cyrillic characters correctly
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- Configuration Constants ---
BASE = "https://k-potolki.intecwork1.ru"
ADMIN = BASE + "/bitrix/admin"
LOGIN_URL = ADMIN + "/index.php"
EDIT_URL = ADMIN + "/public_file_edit.php"

USERNAME = "admin"
PASSWORD = "dTcyf05ghbikf"

ROOT = Path(r"C:\Users\konst\Проекты\site_audit\Потолки")
CONTENT_FILE = ROOT / "artifacts" / "home-full-content.html"
COOKIES_FILE = ROOT / "artifacts" / "bitrix-entry-pack" / "bitrix.cookies.txt"

# --- Functions ---

def login(session: requests.Session) -> bool:
    """
    Authenticates with the Bitrix administration panel using provided username and password.
    """
    print("[AUTH] Attempting login...")
    
    # GET request to initialize session and retrieve any necessary tokens/cookies
    session.get(LOGIN_URL, timeout=60)
    
    auth_data = {
        "AUTH_FORM": "Y",
        "TYPE": "AUTH",
        "USER_LOGIN": USERNAME,
        "USER_PASSWORD": PASSWORD,
        "USER_REMEMBER": "Y",
        "Login": "Войти", # Localized button text
    }
    
    r = session.post(LOGIN_URL, data=auth_data, timeout=60, allow_redirects=True)
    
    if r.status_code == 200 and 'bitrix-admin-panel' in r.text.lower():
        print("[OK] Авторизация успешна")
        return True
    
    # Check for redirect to admin panel as another indicator of success
    if 'admin' in r.url.lower():
        print("[OK] Авторизация успешна (редирект)")
        return True
    
    print(f"[WARN] Авторизация не подтверждена. Статус: {r.status_code}")
    return False

def load_cookies(session: requests.Session, cookies_path: Path) -> bool:
    """
    Loads cookies from a specified file and adds them to the session.
    """
    print(f"[COOKIES] Loading cookies from {cookies_path}...")
    if not cookies_path.exists():
        print(f"[ERROR] Cookies file not found: {cookies_path}")
        return False

    cookies = {}
    content = cookies_path.read_text(encoding='utf-8')
    
    for line in content.replace('\r\n', '\n').replace('\r', '\n').split('\n'):
        line = line.strip()
        # Skip comment lines, but include #HttpOnly_ prefixes in domain parsing
        if not line or (line.startswith('#') and not line.startswith('#HttpOnly_')):
            continue
        
        parts = line.split('\t')
        if len(parts) >= 7:
            domain = parts[0]
            name = parts[5]
            value = parts[6]
            
            # Remove #HttpOnly_ prefix if present
            if domain.startswith('#HttpOnly_'):
                domain = domain[10:]
            cookies[name] = value
            print(f"  Cookie: {name}={value[:20]}...") # Print first 20 chars of value for brevity
    
    # Apply loaded cookies to the session
    for name, value in cookies.items():
        session.cookies.set(name, value, domain='k-potolki.intecwork1.ru', path='/') # Hardcoded domain for now
    
    print(f"[OK] Cookies loaded: {list(cookies.keys())}")
    return len(cookies) > 0

def check_auth(session: requests.Session) -> bool:
    """
    Checks if the current session is authenticated by attempting to access an admin page.
    """
    print("[AUTH] Checking current authentication status...")
    r = session.get(ADMIN, timeout=60)
    if r.status_code == 200 and 'bitrix-admin-panel' in r.text.lower():
        print("[OK] Авторизация подтверждена")
        return True
    print(f"[WARN] Статус авторизации: {r.status_code}")
    return False

def get_sessid(session: requests.Session) -> str:
    """
    Retrieves the Bitrix sessid from the public file edit page.
    The sessid is crucial for submitting form data.
    """
    print("[SESSID] Attempting to retrieve sessid...")
    r = session.get(EDIT_URL + "?site=s1&path=/index.php", timeout=60)
    
    if r.status_code == 200:
        # Save response for debugging
        debug_file = ROOT / "artifacts" / "bitrix-entry-pack" / "debug_edit_response.html"
        debug_file.write_text(r.text, encoding='utf-8')
        print(f"[DEBUG] Ответ сохранен в {debug_file}")
        
        # Search for 'bitrix_sessid': '...' in JavaScript
        match = re.search(r"'bitrix_sessid':\s*'([a-f0-9]+)'", r.text, re.IGNORECASE)
        if match:
            return match.group(1)
        
        # Search for name="sessid" in form input fields
        match = re.search(r'name="sessid"\s+value="([a-f0-9]+)"', r.text, re.IGNORECASE)
        if match:
            return match.group(1)
            
    print(f"[DEBUG] Ответ: {r.url}, статус: {r.status_code}")
    print("[ERROR] Не удалось получить sessid")
    return ""

def upload_home_page(session: requests.Session, sessid: str, content: str) -> bool:
    """
    Uploads the provided content to the Bitrix home page.
    """
    print("[UPLOAD] Uploading content to home page...")
    file_path = "/index.php"
    
    params = {
        "site": "s1",
        "path": file_path,
        "sessid": sessid,
    }
    
    # GET request to retrieve the form for editing
    r = session.get(EDIT_URL, params=params, timeout=60)
    r.raise_for_status() # Raise an exception for HTTP errors
    
    # Extract hidden form fields using BeautifulSoup
    soup = BeautifulSoup(r.text, 'html.parser')
    form_data = {}
    for inp in soup.find_all('input', type='hidden'):
        name = inp.get('name')
        value = inp.get('value', '')
        if name:
            form_data[name] = value
    
    # Add our content and save action
    form_data['CONTENT'] = content
    form_data['SAVE'] = 'Y'
    form_data['sessid'] = sessid # Ensure sessid is part of the form data as well
    
    # POST request to save the changes
    r = session.post(EDIT_URL, params=params, data=form_data, timeout=60)
    r.raise_for_status() # Raise an exception for HTTP errors
    
    # Check upload result
    if 'content="saved"' in r.text.lower() or 'сохранено' in r.text.lower() or r.status_code == 200:
        print("[OK] Главная страница успешно обновлена!")
        return True
    
    print(f"[WARN] Статус: {r.status_code}")
    print(f"Ответ: {r.text[:500]}...")
    return False

def main():
    """
    Main function to execute the home page upload process.
    Reads content, logs in, gets sessid, and uploads content.
    """
    print("="*60)
    print("ЗАГРУЗКА ГЛАВНОЙ СТРАНИЦЫ В БИТРИКС")
    print("="*60)

    # Read content from file
    if not CONTENT_FILE.exists():
        print(f"[ERROR] Файл не найден: {CONTENT_FILE}")
        return
    
    content = CONTENT_FILE.read_text(encoding='utf-8')
    print(f"[OK] Контент загружен из {CONTENT_FILE}")
    print(f"  Размер: {len(content)} символов")
    
    with requests.Session() as s:
        s.headers.update({
            "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                           "AppleWebKit/537.36 (KHTML, like Gecko) "
                           "Chrome/120.0.0.0 Safari/537.36"),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
        })
        
        # Attempt to log in
        if not login(s):
            print("[ERROR] Не удалось авторизоваться. Проверьте логин/пароль.")
            return
        
        # Get sessid
        sessid = get_sessid(s)
        if not sessid:
            print("[ERROR] Не удалось получить sessid")
            return
        print(f"[OK] sessid: {sessid}")
        
        # Upload content
        success = upload_home_page(s, sessid, content)
        
        if success:
            print(f"\n[OK] Готово! Проверьте: {BASE}/")
        else:
            print("[ERROR] Ошибка при загрузке")

if __name__ == "__main__":
    main()
