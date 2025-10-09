# ==============================================
# ⚙️ إعدادات مشروع Django - rbgx
# ==============================================

from pathlib import Path
import os
import cloudinary
import cloudinary.uploader
import cloudinary.api

# ----------------------------------------------
# 📍 المسار الأساسي للمشروع
# ----------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ----------------------------------------------
# 🔐 مفاتيح الأمان
# ----------------------------------------------
SECRET_KEY = 'django-insecure-=z9#3a7fi2-(2avvg@a*m3)i#m8tp1n9)8we8@+dmnekcrlj!5'
DEBUG = True
ALLOWED_HOSTS = []

# ----------------------------------------------
# 🧩 التطبيقات المثبتة
# ----------------------------------------------
INSTALLED_APPS = [
    # 🧱 تطبيقات Django الأساسية
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # ☁️ Cloudinary لتخزين الوسائط
    'cloudinary',
    'cloudinary_storage',

    # 🧩 تطبيقات المشروع
    'accounts',      # إدارة المستخدمين والحسابات
    'dashboard',     # لوحة التحكم والتحليلات
]

# ----------------------------------------------
# 🧱 الطبقات الوسيطة (Middleware)
# ----------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',  # دعم الترجمة
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ----------------------------------------------
# 🌐 إعدادات العناوين (URLs)
# ----------------------------------------------
ROOT_URLCONF = 'rbgx.urls'

# ----------------------------------------------
# 🖼️ إعدادات القوالب (Templates)
# ----------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],   # القوالب العامة للموقع
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# ----------------------------------------------
# 🚀 إعداد WSGI
# ----------------------------------------------
WSGI_APPLICATION = 'rbgx.wsgi.application'

# ----------------------------------------------
# 🗄️ إعداد قاعدة البيانات (SQLite)
# ----------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ----------------------------------------------
# 🔑 تحقق من كلمات المرور
# ----------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ----------------------------------------------
# 🌍 إعداد اللغة والمنطقة الزمنية
# ----------------------------------------------
LANGUAGE_CODE = 'ar'           # اللغة الافتراضية: العربية
TIME_ZONE = 'Asia/Riyadh'      # المنطقة الزمنية: الرياض
USE_I18N = True
USE_L10N = True
USE_TZ = True

# ----------------------------------------------
# 🧱 إعداد الملفات الثابتة (Static Files)
# ----------------------------------------------
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',        # ملفات static أثناء التطوير
]
STATIC_ROOT = BASE_DIR / 'staticfiles'  # لجمع الملفات عند النشر (collectstatic)

# ----------------------------------------------
# 🗂️ إعداد الملفات المرفوعة (Media Files)
# ----------------------------------------------
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ----------------------------------------------
# ☁️ إعدادات Cloudinary لتخزين الوسائط (Media)
# ----------------------------------------------
cloudinary.config(
    cloud_name="dxzjjpwko",
    api_key="247332535525484",
    api_secret="iMypGMJQ_yaZe_QCxk5s5FWzzFQ",
    secure=True
)

# ✅ جعل Django يرفع الملفات إلى Cloudinary تلقائيًا
DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'

# ----------------------------------------------
# 👥 نموذج المستخدم المخصص (Custom User Model)
# ----------------------------------------------
AUTH_USER_MODEL = 'accounts.User'

# ----------------------------------------------
# 🧾 الإعداد الافتراضي للمفاتيح التلقائية
# ----------------------------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
