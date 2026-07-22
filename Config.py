import os

class Config:
    # ====================================
    # Flask Configuration
    # ====================================
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "visionforge_super_secret_key_2026"
    )

    # ====================================
    # Database Configuration
    # ====================================
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:password@localhost/visionforge"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ====================================
    # Upload Configuration
    # ====================================
    UPLOAD_FOLDER = "static/uploads"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "png",
        "jpg",
        "jpeg",
        "gif",
        "webp"
    }

    # ====================================
    # Session Configuration
    # ====================================
    SESSION_PERMANENT = False

    SESSION_TYPE = "filesystem"

    # ====================================
    # Mail Configuration (Optional)
    # ====================================
    MAIL_SERVER = "smtp.gmail.com"

    MAIL_PORT = 587

    MAIL_USE_TLS = True

    MAIL_USE_SSL = False

    MAIL_USERNAME = ""

    MAIL_PASSWORD = ""

    MAIL_DEFAULT_SENDER = ""

    # ====================================
    # Application Information
    # ====================================
    APP_NAME = "VisionForge Studio"

    COMPANY = "VisionForge"

    VERSION = "1.0.0"

    COPYRIGHT = "© 2026 VisionForge Studio"

    DEBUG = True
