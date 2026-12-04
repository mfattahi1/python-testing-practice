import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "applications.db"






def add_application_db(company, role):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO APPLICATIONS (company, role, status)
        values (?,?,?)


        """
        
    ,(company, role, "Applied"))
    connection.commit()
    connection.close()


def get_applications_db():
    # Connect to the database
    connection = sqlite3.connect(DB_PATH)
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