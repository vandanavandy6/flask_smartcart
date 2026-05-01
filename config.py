# config.py
# ------------------------------------
# This file holds all configurations
# like Secret Key, Database connection
# details, Email settings, Razorpay keys etc.
# ------------------------------------

SECRET_KEY = "Vandy"   # used for sessions

# MySQL Database Configuration
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Vandana@1" 
DB_NAME = "smartcart"


# Email SMTP Settings
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'vandanasalla1@gmail.com'
MAIL_PASSWORD = 'ytzi ypsp myfz ppmj'   # Gmail App Password

#razor pay
RAZORPAY_KEY_ID = "rzp_test_SjAh8LpRFPkaqh"
RAZORPAY_KEY_SECRET = "0qZ1REtadeI2mEHP67Zf96VO"
