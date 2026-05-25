import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-2*1xn4*hzp!0^-wc@^y2zy(qkv2)m0$@$3#@-7ul-&4*_ufx_3'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',  # Our app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'easydrive.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Email settings (for contact form)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'






# ============================================================
# JAZZMIN ADMIN DASHBOARD SETTINGS
# ============================================================
JAZZMIN_SETTINGS = {

    # -------------------------------------------------------
    # TITLE & BRANDING
    # -------------------------------------------------------
    "site_title": "Easy_Drive Admin",
    "site_header": "Easy_Drive",
    "site_brand": "Easy_Drive",
    "site_logo": "core/images/logo.png",
    "site_logo_classes": "img-circle",
    "site_icon": "core/images/logo.png",
    "welcome_sign": "Welcome to Easy_Drive Admin Panel",
    "copyright": "Easy_Drive © 2025 — All Rights Reserved",

    # -------------------------------------------------------
    # TOP MENU (navigation bar at the top)
    # -------------------------------------------------------
    "topmenu_links": [
        # Link to the main website
        {
            "name": "🌐 View Website",
            "url": "/",
            "new_window": True
        },
        # Link to contact messages
        {
            "name": "📩 Messages",
            "url": "/admin/core/contactmessage/",
            "new_window": False
        },
        # Link to services
        {
            "name": "📋 Services",
            "url": "/admin/core/service/",
            "new_window": False
        },
        # WhatsApp quick link
        {
            "name": "💬 WhatsApp",
            "url": "https://wa.me/16148964289",
            "new_window": True
        },
    ],

    # -------------------------------------------------------
    # USER MENU (top right corner dropdown)
    # -------------------------------------------------------
    "usermenu_links": [
        {
            "name": "🌐 View Website",
            "url": "/",
            "new_window": True,
            "icon": "fas fa-globe",
        },
        {
            "model": "auth.user"
        },
    ],

    # -------------------------------------------------------
    # SIDEBAR MENU
    # -------------------------------------------------------
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    # Custom sidebar ordering
    "order_with_respect_to": [
        "core",
        "core.contactmessage",
        "core.service",
        "core.testimonial",
        "auth",
    ],

    # Custom sidebar links
    "custom_links": {
        "core": [
            {
                "name": "🌐 View Live Website",
                "url": "/",
                "icon": "fas fa-globe",
                "new_window": True,
            },
            {
                "name": "💬 WhatsApp Chat",
                "url": "https://wa.me/16148964289",
                "icon": "fab fa-whatsapp",
                "new_window": True,
            },
        ]
    },

    # -------------------------------------------------------
    # ICONS FOR MODELS
    # -------------------------------------------------------
    "icons": {
        # Auth
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",

        # Core app
        "core": "fas fa-file-alt",
        "core.contactmessage": "fas fa-envelope",
        "core.service": "fas fa-concierge-bell",
        "core.testimonial": "fas fa-star",
    },

    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle",

    # -------------------------------------------------------
    # UI TWEAKS
    # -------------------------------------------------------
    "related_modal_active": True,
    "custom_css": "core/css/admin_custom.css",
    "custom_js": "core/js/admin_custom.js",
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {
        "auth.user": "collapsible",
        "auth.group": "vertical_tabs",
    },

    # -------------------------------------------------------
    # SEARCH
    # -------------------------------------------------------
    "search_model": ["core.contactmessage", "core.service"],
}

# ============================================================
# JAZZMIN UI TWEAKS
# ============================================================
JAZZMIN_UI_TWEAKS = {
    # Theme color
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,

    # Color scheme
    "brand_colour": "navbar-dark",
    "accent": "accent-blue",
    "navbar": "navbar-dark",
    "no_navbar_border": True,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,

    # Theme
    "theme": "default",
    "dark_mode_theme": None,

    # Button styles
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },

    # Actions buttons
    "actions_sticky_top": True,
}