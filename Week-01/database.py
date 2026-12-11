import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "applications.db"

def init_db(db_path=DB_PATH):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications(
    id INTEGER PRIMARY KEY,
    company TEXT,
    role TEXT,
    status TEXT
    )
    """)
    

    connection.commit()
    connection.close()




def add_application_db(company, role, db_path=DB_PATH):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO APPLICATIONS (company, role, status)
        values (?,?,?)


        """
        
    ,(company, role, "Applied"))
    connection.commit()
    connection.close()


def get_applications_db(db_path=DB_PATH):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM applications")

    applications = cursor.fetchall()
    connection.close()
    return applications

def update_status_db(company, new_status):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE applications
        SET status= ?  
        WHERE company=?
        """ ,  (new_status, company))
    updated_rows = cursor.rowcount
    
    connection.commit()
    connection.close()
    return updated_rows > 0

print(update_status_db("Microsoft", "holding"))
print(get_applications_db())