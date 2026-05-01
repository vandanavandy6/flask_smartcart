import mysql.connector
import config
import bcrypt

def test_register():
    conn = mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME
    )
    cursor = conn.cursor()
    
    password = "testpassword"
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    try:
        cursor.execute(
            "INSERT INTO admin (name, email, password) VALUES (%s, %s, %s)",
            ("Test Admin", "test@admin.com", hashed_password)
        )
        conn.commit()
        print("Success")
    except Exception as e:
        print("Error:", e)

if __name__ == '__main__':
    test_register()
