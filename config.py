"""Configuration for ADINI Community System Bot"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ======================
# TELEGRAM BOT SETTINGS
# ======================
BOT_TOKEN = os.getenv('BOT_TOKEN', '8503728662:AAEYW79wn3kt60GB_STtevK0TYV0sJ_NzTI')
BOT_USERNAME = os.getenv('BOT_USERNAME', 'adinpstbot')

# ======================
# ADMIN SETTINGS
# ======================
ADMIN_IDS = [
    8392361684,  # Main admin
]

# Add additional admins from env if needed
if os.getenv('ADDITIONAL_ADMINS'):
    try:
        ADMIN_IDS.extend(map(int, os.getenv('ADDITIONAL_ADMINS').split(',')))
    except ValueError:
        pass

# ======================
# DATABASE SETTINGS
# ======================
DB_PATH = os.getenv('DB_PATH', 'data/adini_bot.db')
DB_BACKUP_PATH = os.getenv('DB_BACKUP_PATH', 'data/backups')

# ======================
# LOGGING SETTINGS
# ======================
LOG_PATH = os.getenv('LOG_PATH', 'logs')
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# ======================
# APPLICATION SETTINGS
# ======================
MAX_WORKERS = int(os.getenv('MAX_WORKERS', '4'))
REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', '30'))
CONNECTION_POOL_SIZE = int(os.getenv('CONNECTION_POOL_SIZE', '10'))

# ======================
# FEATURE FLAGS
# ======================
MAINTENANCE_MODE = os.getenv('MAINTENANCE_MODE', 'False').lower() == 'true'
DEBUG_MODE = os.getenv('DEBUG_MODE', 'False').lower() == 'true'
ENABLE_BACKUP = os.getenv('ENABLE_BACKUP', 'True').lower() == 'true'
BACKUP_INTERVAL_HOURS = int(os.getenv('BACKUP_INTERVAL_HOURS', '6'))

# ======================
# PST SYSTEM SETTINGS
# ======================
DEFAULT_PST_CHECKIN = int(os.getenv('DEFAULT_PST_CHECKIN', '10'))
DEFAULT_PST_STREAK_BONUS = int(os.getenv('DEFAULT_PST_STREAK_BONUS', '30'))
STREAK_TARGET_DAYS = int(os.getenv('STREAK_TARGET_DAYS', '7'))

# ======================
# KEYBOARD SETTINGS
# ======================
MAX_BUTTONS_PER_ROW = int(os.getenv('MAX_BUTTONS_PER_ROW', '2'))
BACK_BUTTON_EMOJI = '⬅️'
MAIN_MENU_BUTTONS = [
    ('📝 Điểm danh', 'checkin'),
    ('👤 Hồ sơ', 'profile'),
    ('🎁 Đổi quà', 'rewards'),
    ('🎉 Sự kiện', 'events'),
    ('📜 Thể lệ', 'rules'),
    ('☎️ Hỗ trợ', 'support'),
]

# ======================
# EVENT SETTINGS
# ======================
EVENT_TYPES = {
    'random': 'Random',
    'guess': 'Đoán số',
}

GUESS_NUMBER_MIN = 0
GUESS_NUMBER_MAX = 999

# ======================
# PAGINATION SETTINGS
# ======================
ITEMS_PER_PAGE = int(os.getenv('ITEMS_PER_PAGE', '5'))

# ======================
# DEEP LINKS
# ======================
BOT_DEEP_LINK_PREFIX = f'https://t.me/{BOT_USERNAME}?start='

# ======================
# SYSTEM SETTINGS
# ======================
AUTO_CREATE_TABLES = True
AUTO_BACKUP_ON_STARTUP = True
MAX_BACKUP_FILES = 10

# ======================
# RATE LIMITING
# ======================
RATE_LIMIT_ENABLED = True
RATE_LIMIT_CALLS = 30
RATE_LIMIT_PERIOD = 60  # seconds
