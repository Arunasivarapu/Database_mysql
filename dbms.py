import mysql.connector
# mysql.connector is used to connect python with MYSQL
from mysql.connector import Error

# Function to create a connection to the database
def create_connection(host, user, password, database=None):
    """
   creates and return a connection object to MYSQL
    
    :param host: mysql server address (usually 'localhost')
    :param user: usually 'root'
    :param password: password(mysql server password)
    :param database: database name (optional)
    """
    try:
         # attempt to establish a connection with MYSQL
         conn=mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            auth_plugin='mysql_native_password',
            use_pure=True,
            connection_timeout=5
         )

         # check if the connection is successful
         if conn.is_connected():
              print("Connected to MySQL")
              return conn
         # handle connection errors
    except Error as e:
                
                print(f"Error: {e}")
                return None 

def create_database(conn):
       """
       Creates the schoolDB database if it does not already exist.
       """
       cursor=conn.cursor()
       cursor.execute("CREATE DATABASE IF NOT EXISTS schoolDB")
       print("Database ready")

#  Function create tables
def create_tables(conn):
       """
       Creates the students and courses tables in the schoolDB database.
       """
       cursor=conn.cursor()
       
       # Create students table
       cursor.execute("""
            CREATE TABLE IF NOT EXISTS Students(
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                age INT,
                grade VARCHAR(10)
            )
        """)
       # creates classes table with foreign key refernce
       cursor.execute("""
            CREATE TABLE IF NOT EXISTS Classes(
                class_id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT,
                subject VARCHAR(50),
                score INT,
                FOREIGN KEY (student_id) REFERENCES Students(id)
            )
        """)
def reset_tables(conn):
      """
      Docstring for reset_tables
      Deletes all records and resets AUTO_INCREMENT values.
      """ 
      cursor=conn.cursor()
      cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
      cursor.execute("TRUNCATE TABLE Classes")
      cursor.execute("TRUNCATE TABLE Students")
      cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
      conn.commit()
      print("Tables reset")

# insert data into students table
def inser_data(conn):
      """
      Inserts sample data into the Students and Classes tables.
      """
      cursor=conn.cursor()
      
      # Insert sample students
      students=[
          ("Aruna", 19, "9th"),
          ("Gowrieswari", 22, "10th"),
          ("Kavitha", 21, "8th"),
          ("Sowmya", 19, "9th")
      ]
      cursor.executemany("INSERT INTO Students (name, age, grade) VALUES (%s, %s, %s)", students)
      cursor.execute("SELECT id, name FROM Students")
      student_ids={name: id for id, name in cursor.fetchall()}
      classes=[
            (student_ids["Aruna"], "Math", 85),
            (student_ids["Aruna"], "Science", 90),
            (student_ids["Gowrieswari"], "Math", 78),
            (student_ids["Gowrieswari"], "Science", 88),
            (student_ids["Kavitha"], "Math", 92),
            (student_ids["Kavitha"], "Science", 81),
            (student_ids["Sowmya"], "Math", 75),
            (student_ids["Sowmya"], "Science", 89)
    ]
      cursor.executemany("INSERT INTO Classes (student_id, subject, score) VALUES (%s, %s, %s)", classes)
      conn.commit()
      print("Sample data inserted")

# display data
def display_data(conn):
    """
       Docstring for display_data
       
       Displays student records and join query results.
       """
    cursor=conn.cursor()
    print("\n---- Students ----")
    cursor.execute("SELECT * FROM Students")
    for row in cursor.fetchall():
        print(row)
    print("\n---- Student Scores (JOIN) ----")
    cursor.execute("""
        SELECT s.name, c.subject, c.score
        FROM Students s
        JOIN Classes c ON s.id = c.student_id
        """)
    for row in cursor.fetchall():
        print(row)
def update_and_delete(conn):
    """
    Docstring for update_and_delete
    
    Updates Aruna's grade and deletes Sowmya's safely.
    """
    cursor=conn.cursor()
    # Update Aruna's grade to 10th
    cursor.execute("UPDATE Students SET grade = %s WHERE name = %s", ("10th", "Aruna"))

    # Delete Sowmya's  class records first (child table)
    cursor.execute("""
        DELETE FROM Classes 
        WHERE student_id IN (
            SELECT id FROM Students WHERE name = %s
        )
    """, ("Sowmya",))
    # Now delete Sowmya from Students table (parent table)
    cursor.execute(
        "DELETE FROM Students WHERE name = %s",
         ("Sowmya",)
    )
    conn.commit()
    print("Updated Aruna's grade and deleted Sowmya's records")
 
 # main program execution
if __name__ == "__main__":
    # program start message
    print("\n==== Python DBMS PROGRAM SATARTED ====\n")
    #connect to MYSQL server
    server=create_connection("localhost","root","Aruna@2005")
    # create Database
    create_database(server)
    # close server connection
    server.close()
    # connect to schoolDB database
    db=create_connection("localhost","root","Aruna@2005","schoolDB")
    # create tables
    create_tables(db)
    # reset tables for clean execution
    reset_tables(db)
    # insert sample data
    inser_data(db)
    # display data
    display_data(db)
    # update and delete records
    update_and_delete(db)
    # display data after update and delete
    display_data(db)
    # close database connection
    db.close()
    # program end message
    print("\n==== Python DBMS PROGRAM ENDED ====\n")
