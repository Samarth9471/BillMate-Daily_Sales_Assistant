import mysql.connector

class Database:
    def __init__(self):
        # Ask for password securely or hardcode it here if you prefer
        self.password = input("Enter MySQL root password: ")
        
        # Connect to MySQL
        self.conn = mysql.connector.connect(
            host="localhost", 
            user="root", 
            passwd=self.password
        )
        self.cursor = self.conn.cursor()
        self.setup()

    def setup(self):
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS shopdb")
        self.cursor.execute("USE shopdb")
        
        # Create Items Table
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS items(
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            rate FLOAT,
            gst FLOAT)""")
            
        # Create History Table
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS billhis(
            tid INT AUTO_INCREMENT PRIMARY KEY,
            iname VARCHAR(100),
            price FLOAT,
            gstrate FLOAT,
            qty INT,
            gstam FLOAT,
            total FLOAT,
            tm DATETIME)""")
