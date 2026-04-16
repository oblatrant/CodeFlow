import os
import subprocess
import grade_code
import db
import ui_curses

# Student Repos
STUDENT_REPOS = {
    "alice": "https://github.com/CodeFlowClassroom/alice.git",
    "bob": "https://github.com/CodeFlowClassroom/bob.git",
    "carol": "https://github.com/CodeFlowClassroom/carol.git"
}


LOCAL_DIR = "student_repos"  # Folder where repos are cloned

# import ui_curses              
# import database       

def clone_or_pull_repo(student_name, repo_url):
# Clone the student's repo if it doesn't exist; otherwise pull latest.
    path = os.path.join(LOCAL_DIR, student_name)
    
    if not os.path.exists(LOCAL_DIR):
        os.makedirs(LOCAL_DIR)


# Clone or Pull 
    if not os.path.exists(path):
        print(f"Cloning {student_name}'s repo...")
        subprocess.run(["git", "clone", repo_url, path])
    else:
        print(f"Pulling latest for {student_name}...")
        subprocess.run(["git", "-C", path, "pull"])



# Save Submisson (Database)
    submission_id = db.save_submission(
        student_name,
        "Assignment",
        path
    )


# Grading
    grade, output, passed_checks, failed_checks = grade_code.grade_code(
        student_name,
        path
    )

# Save Grade (Database)
    db.save_grade(
        submission_id,
        grade,
        f"Passed: {passed_checks} | Failed: {failed_checks}"
    )


# Ouput
    print(f"\n{student_name} Grade: {grade}%")
    print(f"Output:\n{output}")

    print("Passed Checks:")
    for check in passed_checks:
        print("  ✔", check)

        print("Failed Checks:")
    for check in failed_checks:
         print("  X", check)

    print("\n------------------------")



def update_all_repos():
# Update all student repos
    for student, url in STUDENT_REPOS.items():
        clone_or_pull_repo(student, url)

if __name__ == "__main__":
    db.init_db()
    update_all_repos()

      # launch UI
    import curses
    curses.wrapper(ui_curses.main)
