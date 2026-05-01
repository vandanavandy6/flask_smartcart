import mysql.connector
import config

def check_admin():
    conn = mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM admin WHERE email = 'test@admin.com'")
    row = cursor.fetchone()
    print("Admin row:", row)
    
if __name__ == '__main__':
    check_admin()
