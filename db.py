# DATABASE:

# Use sqlite and name the file db.py
# Name the database codeflow.db 
# SQLite app 

# init_db() - create tables 
# save_submission(student_name, assignment_name, file_path) - insert submission row
# save_grade(submission_id, score, feedback) - insert grade row
# get_feedback(student_name, assignment_name) - retrieve latest feedback

import sqlite3


def init_db():      #create tables for submissions and grades
    connection_obj = sqlite3.connect('codeflow.db')

    cursor_obj = connection_obj.cursor()

    table_creation_query_submission = """
        CREATE TABLE IF NOT EXISTS SUBMISSION (
            Submission_id INTEGER PRIMARY KEY AUTOINCREMENT,
            Student_name VARCHAR (255),
            Assignment_name VARCHAR (255),
            File_path VARCHAR(255)
        );
    """

    table_creation_query_grades = """
        CREATE TABLE IF NOT EXISTS GRADES (
            Grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
            Submission_id INT,
            Score REAL,
            Feedback VARCHAR(255)
        );
    """
    cursor_obj.execute(table_creation_query_submission)

    cursor_obj.execute(table_creation_query_grades)
    
    connection_obj.commit()

    print("table is ready!")

    connection_obj.close()

def save_submission(student_name, assignment_name, file_path):      #record student submission
    connection_obj = sqlite3.connect('codeflow.db')
    
    cursor_obj = connection_obj.cursor()

    cursor_obj.execute("""
        INSERT INTO SUBMISSION (Student_name, Assignment_name, File_path)
        VALUES (:student, :assignment, :path)
    """, {
        "student": student_name, 
        "assignment": assignment_name, 
        "path": file_path
    })

    connection_obj.commit()

    submission_id = cursor_obj.lastrowid 

    connection_obj.close()

    print("submission has been saved")

    return submission_id   


def save_grade(submission_id, score, feedback):     #store grading results
    connection_obj = sqlite3.connect('codeflow.db')
    
    cursor_obj = connection_obj.cursor()

    cursor_obj.execute("""
        INSERT INTO GRADES (Submission_id, Score, Feedback)
        VALUES (:submission_id, :score, :feedback)
    """, {
        "submission_id": submission_id,
        "score": score,
        "feedback": feedback
    })

    connection_obj.commit()

    connection_obj.close()

    print("grades have been saved")

def get_feedback(student_name, assignment_name):    #return latest feedback
    connection_obj = sqlite3.connect('codeflow.db')
    cursor_obj = connection_obj.cursor()

    cursor_obj.execute("""
        SELECT g.Feedback
        FROM GRADES g
        JOIN SUBMISSION s
          ON g.Submission_id = s.Submission_id
        WHERE s.Student_name = :student
          AND s.Assignment_name = :assignment
        ORDER BY g.Grade_id DESC
        LIMIT 1
    """, {
        "student": student_name,
        "assignment": assignment_name
    })

    row = cursor_obj.fetchone()
    connection_obj.close()

    if row:
        return row[0]
    else:
        return None
