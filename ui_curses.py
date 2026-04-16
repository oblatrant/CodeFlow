import curses
import os
import db
import grade_code


# Main menu screen
def main_menu(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "===== CodeFlow =====")
    stdscr.addstr(1, 0, "1. View assignments")
    stdscr.addstr(2, 0, "2. Submit assignment")
    stdscr.addstr(3, 0, "3. View feedback")
    stdscr.addstr(4, 0, "4. Exit")
    stdscr.addstr(6, 0, "Select option: ")
    stdscr.refresh()


# Show assignment list
def show_assignments(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Assignments:")
    stdscr.addstr(1, 0, "- Hello World")
    stdscr.addstr(2, 0, "Press any key to go back")
    stdscr.refresh()
    stdscr.getch()


# Submit assignment and grade it
def submit(stdscr):
    curses.echo()  # allow typing

    stdscr.clear()
    stdscr.addstr(0, 0, "Enter name: ")
    name = stdscr.getstr(0, 12).decode()

    stdscr.addstr(1, 0, "Enter assignment: ")
    assignment = stdscr.getstr(1, 18).decode()

    curses.noecho()

    # Path to student's repo (same as your backend)
    path = os.path.join("student_repos", name)

    # Save submission to database
    sub_id = db.save_submission(name, assignment, path)

    # Run grading system
    grade, output, passed, failed = grade_code.grade_code(name, path)

    # Save grade + feedback
    feedback = f"Passed: {passed} | Failed: {failed}"
    db.save_grade(sub_id, grade, feedback)

    # Display results
    stdscr.clear()
    stdscr.addstr(0, 0, f"Grade: {grade}%")
    stdscr.addstr(2, 0, f"Output: {output}")
    stdscr.addstr(4, 0, "Press any key to continue")
    stdscr.refresh()
    stdscr.getch()


# View feedback from database
def view_feedback(stdscr):
    curses.echo()

    stdscr.clear()
    stdscr.addstr(0, 0, "Enter name: ")
    name = stdscr.getstr(0, 12).decode()

    stdscr.addstr(1, 0, "Enter assignment: ")
    assignment = stdscr.getstr(1, 18).decode()

    curses.noecho()

    # Get feedback from database
    result = db.get_feedback(name, assignment)

    stdscr.clear()
    if result:
        stdscr.addstr(0, 0, f"Feedback: {result}")
    else:
        stdscr.addstr(0, 0, "No feedback found")

    stdscr.addstr(2, 0, "Press any key to continue")
    stdscr.refresh()
    stdscr.getch()


# Main program loop
def main(stdscr):
    db.init_db()  # make sure database is ready

    while True:
        main_menu(stdscr)
        key = stdscr.getch()

        if key == ord('1'):
            show_assignments(stdscr)
        elif key == ord('2'):
            submit(stdscr)
        elif key == ord('3'):
            view_feedback(stdscr)
        elif key == ord('4'):
            break


# Start curses program
if __name__ == "__main__":
    curses.wrapper(main)