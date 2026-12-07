#!/usr/bin/env python3
"""
generate_po.py — генерирует .po файлы для KDE, GNOME и XFCE
из словаря data/en_bua_dict.json + ручного набора UI-терминов.

Использование:
    python3 generate_po.py

Перезаписывает все .po файлы в:
    ../kde-bua/po/
    ../gnome-bua/po/
    ../xfce-bua/po/

И создаёт мастер-файл <de>-bua-master.po в каждой папке.
"""
import json
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
DICT_PATH = ROOT / "data" / "en_bua_dict.json"

NOW = datetime.now().strftime("%Y-%m-%d %H:%M%z")
YEAR = datetime.now().year


# ===== Ручные UI-термины из Microsoft Buryat Style Guide =====
UI_TERMS = {
    # Действия / кнопки
    "Save": "Хадагалха", "Save as": "Гэжэ хадагалха",
    "Open": "Нээхэ", "Close": "Хааха",
    "Cut": "Хайшалха", "Copy": "Хуулаха", "Paste": "Оруулха",
    "Delete": "Усадхаха", "Remove": "Арилгаха",
    "Cancel": "Болилго", "OK": "ОК",
    "Yes": "Тиимэ", "No": "Үгы",
    "Apply": "Хэрэглэхэ", "Help": "Туһаламжа",
    "New": "Бүтээхэ", "Edit": "Заһалга", "View": "Үзүүлгэ",
    "File": "Файл", "Tools": "Зэбсэгүүд",
    "Settings": "Тааралдуулга", "Options": "Шэлэлтэнүүд",
    "Preferences": "Тааралдуулганууд", "Properties": "Шанарнууд",
    "About": "Тухай", "Exit": "Гараха", "Quit": "Гараха",
    "Back": "Урдандаа", "Forward": "Урагшаа",
    "Next": "Саашань", "Previous": "Урдахи",
    "Refresh": "Шэнэлхэ", "Reload": "Дахин ашаалха",
    "Search": "Бэдэрэлгэ", "Find": "Бэдэрхэ", "Replace": "Һэлгэхэ",
    "Print": "Хэблэхэ", "Undo": "Болюулха", "Redo": "Дахин хэхэ",
    "Select All": "Бүгэдые тэмдэглэхэ", "Selection": "Тэмдэглэлгэ",

    # Меню / категории
    "Window": "Сонхо", "Windows": "Сонхонууд", "Menu": "Меню",
    "Toolbar": "Зэбсэгэй хабтагай", "Status": "Байдал",
    "Information": "Мэдээсэл", "Warning": "Анхааралга",
    "Error": "Алдуу", "Question": "Асуудал", "Success": "Амжалта",
    "Spelling": "Зүб бэшэлгэ",

    # Файлы
    "Folder": "Хабтаһан", "Directory": "Хабтаһан",
    "File name": "Файлай нэрэ", "Files": "Файлнууд",
    "Folders": "Хабтаһанууд", "Documents": "Документнүүд",
    "Pictures": "Зурагууд", "Music": "Хүгжэм", "Videos": "Видео",
    "Downloads": "Татаагдаһан", "Desktop": "Ажалай шэрээ",
    "Home": "Гэр", "Trash": "Хогой саба",
    "Move to Trash": "Хогой саба руу шэлжүүлхэ",
    "Recent": "Һүүлшын", "Bookmarks": "Тэмдэгнүүд",

    # Сеть
    "Network": "Һүлжээн", "Internet": "Интернет",
    "Connection": "Холболго", "Connect": "Холбохо",
    "Disconnect": "Холболго таһалха", "Server": "Сервер",
    "Address": "Хаяг", "Username": "Хэрэглэгшын нэрэ",
    "Password": "Нюуса үгэ", "Login": "Орохо", "Logout": "Гараха",
    "Sign in": "Орохо", "Sign out": "Гараха",

    # Система
    "System": "Систем", "Computer": "Компьютер",
    "Device": "Түхеэрэмжэ", "Devices": "Түхеэрэмжэнүүд",
    "Hardware": "Тоног түхеэрэмжэ", "Software": "Программа хангалта",
    "Application": "Программа", "Applications": "Программанууд",
    "Process": "Процесс", "Memory": "Хүгшэн", "Disk": "Диск",
    "Volume": "Шангадал", "Brightness": "Гэрэлтэлгэ",
    "Battery": "Батарей", "Power": "Хүсэн",
    "Shutdown": "Унтараалга", "Restart": "Дахин асаалга",
    "Suspend": "Зогсоолго", "Hibernate": "Унтахые",
    "Lock": "Хаалга", "Unlock": "Нээлгэ",

    # Plasma / окружения
    "Activities": "Эдэбхинүүд", "Activity": "Эдэбхи",
    "Workspace": "Ажалай талмай", "Workspaces": "Ажалай талмайнууд",
    "Panel": "Хабтагай", "Widget": "Виджет", "Widgets": "Виджетнүүд",
    "Theme": "Темэ", "Wallpaper": "Хана", "Screen": "Дэлгэсэ",
    "Display": "Үзүүлгэ", "Notifications": "Соносхолнууд",
    "Notification": "Соносхол",
    "Show Desktop": "Ажалай шэрээ харуулха",
    "Lock Screen": "Дэлгэсэ хаалга", "Log Out": "Гараха",
    "Switch User": "Хэрэглэгшэ һэлгэхэ",

    # Окна / mutter / xfwm
    "Minimize": "Багадхуулха", "Maximize": "Ехэдхүүлхэ",
    "Move": "Шэлжүүлхэ", "Resize": "Хэмжээ хубилгаха",
    "Always on Top": "Үргэлжэ дээрэ",
    "Always on Visible Workspace": "Бүгэдэ талмайнуудта",

    # Терминал
    "New Window": "Шэнэ сонхо", "New Tab": "Шэнэ таб",
    "Tab": "Таб", "Tabs": "Табнууд",

    # Параметры
    "Background": "Дэбисхэр", "Foreground": "Урда үнгэ",
    "Font": "Үсэг", "Fonts": "Үсэгүүд", "Size": "Хэмжээ",
    "Color": "Үнгэ", "Colors": "Үнгэнүүд",
    "Language": "Хэлэн", "Region": "Можо нютаг",
    "Keyboard": "Тобшолуур", "Mouse": "Хулгана",
    "Touchpad": "Хүрэлсэхэ хабтагай",
    "Sound": "Абяан", "Audio": "Аудио",
    "Bluetooth": "Bluetooth", "Wi-Fi": "Wi-Fi",
    "Date": "Үдэр", "Time": "Саг",
    "Date & Time": "Үдэр ба саг",
    "Users": "Хэрэглэгшэд", "User": "Хэрэглэгшэ",
    "Accounts": "Дансанууд", "Account": "Данса",
    "Privacy": "Хубиин дүримүүд",
    "Sharing": "Хубаалга", "Updates": "Шэнэлэлтэнүүд",
    "Install": "Тодхохо", "Uninstall": "Усадхаха",
    "Update": "Шэнэлхэ",

    # Действия общие
    "Add": "Нэмэхэ", "Insert": "Оруулха", "Create": "Бүтээхэ",
    "Build": "Барилга", "Run": "Ябуулха", "Stop": "Зогсоохо",
    "Pause": "Зогсоолго", "Play": "Тоглуулха",
    "Start": "Эхилэлгэ", "Finish": "Дүүргэхэ",
    "Done": "Бэлэн", "Loading": "Ашаалжа байна",
    "Saving": "Хадагалжа байна", "Please wait": "Хүлеэгты",
    "Welcome": "Буужа хайрлагты",
}


# ===== Компоненты для каждого DE =====
KDE_COMPONENTS = {
    "kdelibs4": [
        "Save", "Open", "Close", "Cancel", "OK", "Yes", "No", "Help",
        "File", "Edit", "View", "Tools", "Settings", "About", "Exit", "Quit",
        "New", "Apply", "Undo", "Redo", "Cut", "Copy", "Paste", "Delete",
        "Find", "Replace", "Print", "Select All", "Properties", "Back",
        "Forward", "Next", "Previous", "Refresh", "Reload", "Search",
        "Error", "Warning", "Information", "Question",
    ],
    "dolphin": [
        "File", "Edit", "View", "Go", "Tools", "Settings", "Help",
        "Open", "New", "Folder", "Directory", "Documents", "Pictures",
        "Music", "Videos", "Downloads", "Desktop", "Home", "Trash",
        "Move to Trash", "Recent", "Bookmarks", "File name", "Files",
        "Folders", "Properties", "Delete", "Copy", "Cut", "Paste",
        "Refresh", "Search",
    ],
    "kwin": [
        "Window", "Windows", "Workspace", "Close", "Minimize", "Maximize",
        "Activities", "Activity", "Desktop",
    ],
    "plasma-desktop": [
        "Activities", "Activity", "Workspace", "Panel", "Widget",
        "Widgets", "Theme", "Wallpaper", "Screen", "Display",
        "Notifications", "Notification", "Settings",
    ],
    "systemsettings": [
        "Settings", "Preferences", "System", "Network", "Hardware",
        "Software", "Display", "Screen", "Theme", "Wallpaper",
        "Brightness", "Battery", "Power", "Volume", "Devices",
    ],
    "konsole": [
        "File", "Edit", "View", "Settings", "Help", "New", "Close",
        "Copy", "Paste", "Find", "Quit", "Tools",
    ],
    "kio": [
        "Connection", "Connect", "Disconnect", "Server", "Address",
        "Username", "Password", "Network", "Internet", "Login",
    ],
    "kscreenlocker": ["Lock", "Unlock", "Password", "Login", "Username"],
    "powerdevil": [
        "Battery", "Power", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Brightness",
    ],
    "kglobalaccel": ["Cancel", "OK", "Apply"],
}

GNOME_COMPONENTS = {
    "gnome-shell": [
        "Activities", "Activity", "Workspace", "Workspaces",
        "Show Desktop", "Lock Screen", "Log Out", "Switch User",
        "Shutdown", "Restart", "Suspend", "Hibernate",
        "Settings", "Notifications", "Notification",
        "Search", "Applications", "Windows", "Window",
        "Volume", "Brightness", "Battery", "Power",
        "Network", "Internet", "Bluetooth", "Wi-Fi",
        "Date & Time", "Date", "Time",
    ],
    "nautilus": [
        "File", "Edit", "View", "Go", "Tools", "Help",
        "New", "New Window", "New Tab", "Open", "Close",
        "Save", "Save as", "Delete", "Move to Trash", "Trash",
        "Copy", "Cut", "Paste", "Properties",
        "Folder", "Folders", "File name", "Files",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Desktop", "Home", "Recent", "Bookmarks",
        "Search", "Find", "Refresh", "Connect",
    ],
    "gnome-control-center": [
        "Settings", "Preferences", "System",
        "Network", "Wi-Fi", "Bluetooth",
        "Display", "Screen", "Brightness",
        "Sound", "Audio", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date & Time", "Region", "Language",
        "Users", "Accounts", "Privacy",
        "Sharing", "Updates", "Battery", "Power",
        "Notifications", "Devices",
        "Theme", "Wallpaper", "Background",
    ],
    "gnome-terminal": [
        "File", "Edit", "View", "Search", "Tabs", "Help",
        "New", "New Window", "New Tab", "Close", "Quit",
        "Copy", "Paste", "Find", "Tab",
        "Settings", "Preferences",
    ],
    "mutter": [
        "Window", "Windows", "Workspace", "Workspaces",
        "Close", "Minimize", "Maximize", "Move", "Resize",
        "Always on Top", "Always on Visible Workspace",
    ],
    "gnome-session": [
        "Log Out", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Cancel", "OK", "Lock",
    ],
    "gedit": [
        "File", "Edit", "View", "Search", "Tools", "Documents", "Help",
        "New", "Open", "Save", "Save as", "Print", "Close", "Quit",
        "Undo", "Redo", "Cut", "Copy", "Paste", "Delete", "Select All",
        "Find", "Replace", "Settings", "Preferences",
    ],
    "gtk30": [
        "OK", "Cancel", "Apply", "Help", "Yes", "No", "Close",
        "Save", "Open", "Print", "Delete", "Add", "Remove",
        "Font", "Color", "Size", "Folder", "File name",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Home", "Desktop",
    ],
    "gtk40": [
        "OK", "Cancel", "Apply", "Help", "Yes", "No", "Close",
        "Save", "Open", "Print", "Delete", "Add", "Remove",
        "Font", "Color", "Size", "Folder", "File name",
    ],
    "glib20": ["Error", "Warning", "Information", "Yes", "No", "OK", "Cancel"],
}

CINNAMON_COMPONENTS = {
    "cinnamon": [
        "Activities", "Workspace", "Workspaces",
        "Show Desktop", "Lock Screen", "Log Out", "Switch User",
        "Shutdown", "Restart", "Suspend", "Hibernate",
        "Settings", "Notifications", "Notification",
        "Search", "Applications", "Windows", "Window",
        "Volume", "Brightness", "Battery", "Power",
        "Network", "Internet", "Bluetooth", "Wi-Fi",
        "Date & Time", "Date", "Time", "Menu", "Panel",
        "Theme", "Wallpaper", "Background",
    ],
    "nemo": [
        "File", "Edit", "View", "Go", "Tools", "Help",
        "New", "New Window", "New Tab", "Open", "Close",
        "Save", "Save as", "Delete", "Move to Trash", "Trash",
        "Copy", "Cut", "Paste", "Properties",
        "Folder", "Folders", "File name", "Files",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Desktop", "Home", "Recent", "Bookmarks",
        "Search", "Find", "Refresh", "Connect",
    ],
    "cinnamon-settings-daemon": [
        "Settings", "Preferences", "Display", "Brightness",
        "Volume", "Battery", "Power", "Keyboard", "Mouse",
        "Notifications", "Wallpaper",
    ],
    "cinnamon-control-center": [
        "Settings", "Preferences", "System",
        "Network", "Wi-Fi", "Bluetooth",
        "Display", "Screen", "Brightness",
        "Sound", "Audio", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date & Time", "Region", "Language",
        "Users", "Accounts", "Privacy",
        "Battery", "Power", "Notifications",
        "Theme", "Wallpaper", "Background",
    ],
    "muffin": [
        "Window", "Windows", "Workspace", "Workspaces",
        "Close", "Minimize", "Maximize", "Move", "Resize",
        "Always on Top", "Always on Visible Workspace",
    ],
    "cinnamon-screensaver": [
        "Lock", "Unlock", "Password", "Username", "Login",
    ],
    "cinnamon-session": [
        "Log Out", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Cancel", "OK", "Lock",
    ],
    "xed": [
        "File", "Edit", "View", "Search", "Tools", "Help",
        "New", "Open", "Save", "Save as", "Print", "Close", "Quit",
        "Undo", "Redo", "Cut", "Copy", "Paste", "Delete", "Select All",
        "Find", "Replace", "Settings", "Preferences",
    ],
}

MATE_COMPONENTS = {
    "mate-panel": [
        "Panel", "Menu", "Applications", "Settings",
        "Show Desktop", "Workspaces", "Workspace",
        "Add", "Remove", "Properties", "Close",
        "Volume", "Battery", "Notifications",
    ],
    "marco": [
        "Window", "Windows", "Workspace", "Workspaces",
        "Close", "Minimize", "Maximize", "Move", "Resize",
        "Always on Top", "Always on Visible Workspace",
    ],
    "caja": [
        "File", "Edit", "View", "Go", "Tools", "Help",
        "New", "New Window", "New Tab", "Open", "Close",
        "Save", "Delete", "Move to Trash", "Trash",
        "Copy", "Cut", "Paste", "Properties",
        "Folder", "Folders", "File name", "Files",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Desktop", "Home", "Bookmarks",
        "Search", "Refresh",
    ],
    "mate-control-center": [
        "Settings", "Preferences", "System",
        "Display", "Screen", "Brightness",
        "Sound", "Audio", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date & Time", "Region", "Language",
        "Users", "Accounts",
        "Theme", "Wallpaper", "Background",
        "Font", "Color", "Notifications",
        "Network", "Wi-Fi", "Bluetooth",
    ],
    "mate-terminal": [
        "File", "Edit", "View", "Search", "Terminal", "Tabs", "Help",
        "New", "New Window", "New Tab", "Close", "Quit",
        "Copy", "Paste", "Find", "Tab",
        "Settings", "Preferences",
    ],
    "mate-session-manager": [
        "Log Out", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Cancel", "OK", "Lock", "Lock Screen",
        "Switch User",
    ],
    "mate-screensaver": [
        "Lock", "Unlock", "Password", "Username", "Login",
    ],
    "mate-power-manager": [
        "Battery", "Power", "Brightness",
        "Shutdown", "Restart", "Suspend", "Hibernate",
        "Settings", "Lock Screen",
    ],
    "pluma": [
        "File", "Edit", "View", "Search", "Tools", "Documents", "Help",
        "New", "Open", "Save", "Save as", "Print", "Close", "Quit",
        "Undo", "Redo", "Cut", "Copy", "Paste", "Delete", "Select All",
        "Find", "Replace", "Settings", "Preferences",
    ],
    "mate-desktop": [
        "Desktop", "Wallpaper", "Background",
        "Settings", "Properties",
    ],
}

LXQT_COMPONENTS = {
    "lxqt-panel": [
        "Panel", "Menu", "Applications", "Settings",
        "Show Desktop", "Workspaces", "Workspace",
        "Add", "Remove", "Properties", "Close",
        "Volume", "Battery", "Notifications",
    ],
    "lxqt-config": [
        "Settings", "Preferences", "System",
        "Display", "Screen", "Brightness",
        "Sound", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date", "Time", "Region", "Language",
        "Theme", "Wallpaper", "Background",
        "Font", "Color",
    ],
    "pcmanfm-qt": [
        "File", "Edit", "View", "Go", "Tools", "Help",
        "New", "Open", "Close",
        "Delete", "Move to Trash", "Trash",
        "Copy", "Cut", "Paste", "Properties",
        "Folder", "Folders", "File name", "Files",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Desktop", "Home", "Bookmarks",
        "Search", "Refresh",
    ],
    "qterminal": [
        "File", "Edit", "View", "Tabs", "Help",
        "New", "New Window", "New Tab", "Close", "Quit",
        "Copy", "Paste", "Find",
        "Settings", "Preferences",
    ],
    "lxqt-session": [
        "Log Out", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Cancel", "OK", "Lock", "Lock Screen",
        "Switch User",
    ],
    "lxqt-runner": [
        "Search", "Find", "Applications", "Run", "Close",
    ],
    "lxqt-powermanagement": [
        "Battery", "Power", "Brightness",
        "Shutdown", "Restart", "Suspend", "Hibernate",
        "Settings",
    ],
    "lxqt-notificationd": [
        "Notifications", "Notification",
        "Information", "Warning", "Error",
    ],
    "lxqt-openssh-askpass": ["Password", "OK", "Cancel"],
    "lxqt-policykit": ["Password", "OK", "Cancel", "Apply"],
}

BUDGIE_COMPONENTS = {
    "budgie-desktop": [
        "Desktop", "Wallpaper", "Background",
        "Panel", "Menu", "Applications",
        "Settings", "Notifications", "Notification",
        "Workspaces", "Workspace", "Window", "Windows",
        "Volume", "Brightness", "Battery", "Power",
        "Date & Time",
    ],
    "budgie-control-center": [
        "Settings", "Preferences", "System",
        "Network", "Wi-Fi", "Bluetooth",
        "Display", "Screen", "Brightness",
        "Sound", "Audio", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date & Time", "Region", "Language",
        "Users", "Accounts", "Privacy",
        "Battery", "Power", "Notifications",
        "Theme", "Wallpaper", "Background",
    ],
    "budgie-screensaver": [
        "Lock", "Unlock", "Password", "Login", "Username",
    ],
    "raven": [
        "Notifications", "Settings", "Calendar", "Date", "Time",
    ],
    # Budgie использует mutter (от GNOME) или собственный muffin-based
    "budgie-mutter": [
        "Window", "Windows", "Workspace", "Workspaces",
        "Close", "Minimize", "Maximize", "Move", "Resize",
        "Always on Top", "Always on Visible Workspace",
    ],
    # Budgie использует Nautilus как файловый менеджер (если установлен) или Files
    # Для базовых строк дублируем минимум:
    "gnome-terminal": [
        "File", "Edit", "View", "Search", "Tabs", "Help",
        "New", "New Window", "New Tab", "Close", "Quit",
        "Copy", "Paste", "Find", "Tab",
        "Settings", "Preferences",
    ],
}

XFCE_COMPONENTS = {
    "xfce4-panel": [
        "Panel", "Settings", "Preferences", "Properties",
        "Add", "Remove", "Close", "Quit",
        "Workspaces", "Show Desktop", "Menu", "Applications",
        "Volume", "Battery", "Notifications",
    ],
    "xfwm4": [
        "Window", "Windows", "Workspace", "Workspaces",
        "Close", "Minimize", "Maximize", "Move", "Resize",
        "Always on Top", "Always on Visible Workspace",
    ],
    "thunar": [
        "File", "Edit", "View", "Go", "Tools", "Help",
        "New", "New Window", "New Tab", "Open", "Close",
        "Delete", "Move to Trash", "Trash",
        "Copy", "Cut", "Paste", "Properties",
        "Folder", "Folders", "File name", "Files",
        "Documents", "Pictures", "Music", "Videos", "Downloads",
        "Desktop", "Home", "Bookmarks",
        "Refresh", "Search", "Find",
    ],
    "xfce4-settings": [
        "Settings", "Preferences", "System",
        "Display", "Screen", "Brightness",
        "Sound", "Audio", "Volume",
        "Keyboard", "Mouse", "Touchpad",
        "Date & Time", "Region", "Language",
        "Users", "Accounts",
        "Theme", "Wallpaper", "Background",
        "Font", "Color", "Notifications",
    ],
    "xfce4-terminal": [
        "File", "Edit", "View", "Tabs", "Help",
        "New", "New Window", "New Tab", "Close", "Quit",
        "Copy", "Paste", "Find",
        "Settings", "Preferences",
    ],
    "xfce4-session": [
        "Log Out", "Shutdown", "Restart", "Suspend",
        "Hibernate", "Cancel", "OK", "Lock", "Lock Screen",
        "Switch User",
    ],
    "xfce4-appfinder": [
        "Search", "Find", "Applications", "Settings",
        "Run", "Close", "Cancel",
    ],
    "xfce4-power-manager": [
        "Battery", "Power", "Brightness",
        "Shutdown", "Restart", "Suspend", "Hibernate",
        "Settings", "Lock Screen",
    ],
    "mousepad": [
        "File", "Edit", "View", "Search", "Help",
        "New", "Open", "Save", "Save as", "Print", "Close", "Quit",
        "Undo", "Redo", "Cut", "Copy", "Paste", "Delete", "Select All",
        "Find", "Replace", "Settings", "Preferences",
    ],
    "xfdesktop": [
        "Desktop", "Wallpaper", "Background",
        "Menu", "Settings", "Properties",
        "Trash", "Files",
    ],
}


# ===== Утилиты .po =====
def po_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def po_header(component: str) -> str:
    return (
        f"# Buryat translation for {component}\n"
        f"# Copyright (C) {YEAR}\n"
        f"# This file is distributed under the same license as the {component} package.\n"
        "#\n"
        'msgid ""\n'
        'msgstr ""\n'
        f'"Project-Id-Version: {component}\\n"\n'
        '"Report-Msgid-Bugs-To: \\n"\n'
        f'"POT-Creation-Date: {NOW}\\n"\n'
        f'"PO-Revision-Date: {NOW}\\n"\n'
        '"Last-Translator: Buryat Translation Team\\n"\n'
        '"Language-Team: Buryat\\n"\n'
        '"Language: bua\\n"\n'
        '"MIME-Version: 1.0\\n"\n'
        '"Content-Type: text/plain; charset=UTF-8\\n"\n'
        '"Content-Transfer-Encoding: 8bit\\n"\n'
        '"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
    )


def entry(msgid: str, msgstr: str) -> str:
    return f'msgid "{po_escape(msgid)}"\nmsgstr "{po_escape(msgstr)}"\n\n'


def write_po(path: Path, component: str, keys: list, translations: dict) -> int:
    content = po_header(component)
    seen = set()
    count = 0
    for k in keys:
        if k in seen:
            continue
        seen.add(k)
        tr = translations.get(k) or translations.get(k.lower())
        if not tr:
            for src, dst in translations.items():
                if src.lower() == k.lower():
                    tr = dst
                    break
        if tr:
            content += entry(k, tr)
            count += 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return count


def write_master(path: Path, component: str, translations: dict) -> int:
    content = po_header(component)
    for en, bua in sorted(translations.items(), key=lambda x: x[0].lower()):
        content += entry(en, bua)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return len(translations)


def main():
    if not DICT_PATH.exists():
        print(f"ОШИБКА: не найден {DICT_PATH}")
        print("Сначала запустите merge_glossary.py")
        return

    with open(DICT_PATH, "r", encoding="utf-8") as f:
        en_bua_list = json.load(f)

    # Объединение: ручные термины приоритетны
    translations = dict(UI_TERMS)
    for item in en_bua_list:
        en = item["en"]
        bua = item["bua"]
        if en not in translations:
            translations[en] = bua

    print(f"Всего EN→BUA: {len(translations)}")

    de_components = [
        ("kde-bua", KDE_COMPONENTS),
        ("gnome-bua", GNOME_COMPONENTS),
        ("xfce-bua", XFCE_COMPONENTS),
        ("cinnamon-bua", CINNAMON_COMPONENTS),
        ("mate-bua", MATE_COMPONENTS),
        ("lxqt-bua", LXQT_COMPONENTS),
        ("budgie-bua", BUDGIE_COMPONENTS),
    ]

    for de_name, components in de_components:
        po_dir = ROOT / de_name / "po"
        print(f"\n=== {de_name} ===")
        for comp, keys in components.items():
            n = write_po(po_dir / f"{comp}.po", comp, keys, translations)
            print(f"  {comp}.po — {n} строк")
        master = de_name + "-master"
        n = write_master(po_dir / f"{master}.po", master, translations)
        print(f"  {master}.po — {n} строк")


if __name__ == "__main__":
    main()
