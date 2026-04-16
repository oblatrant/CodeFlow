import os
import subprocess

#The number of goals that are defined for the assignment
numOfgoals = 3 

#Boolean for determining if the program can run
runnable = False

#Number of goals reached
numberOfGoalsCompleted = 0

#Users grade
grade = 0.0

#Number of matching key code lines in user code
numOfMatchingLines = 0

#Each line of code the user writes is stored in a list
linesOfCode = []

#Key lines of code decided by the professor to determine if the student is following the lesson
keyLinesOfCode = ['print("Hello, World!")']

#Output of the code
output = ""

#Key outputs to determine if the code functions properly 
keyOutput = "Hello, World!"



# Load student code
def load_student_code(repo_path):
    global linesOfCode
    file_path = os.path.join(repo_path, "student_code.py")

    with open(file_path, "r") as f:
        linesOfCode = f.readlines()



# Run student code
def run_student_code(repo_path):
    global output, runnable

    result = subprocess.run(
        ["python3", "student_code.py"],
        cwd=repo_path,
        capture_output=True,
        text=True
    )

    output = result.stdout.strip()

    if output != "":
        runnable = True



# MAIN GRADING FUNCTION
def grade_code(student_name, repo_path):

    global numberOfGoalsCompleted, numOfMatchingLines, grade, runnable

    numberOfGoalsCompleted = 0
    numOfMatchingLines = 0
    runnable = False

    passed_checks = []
    failed_checks = []

# Load + run student code
    load_student_code(repo_path)
    run_student_code(repo_path)

  
# CHECK 1: Program runs
    if runnable == True:
        numberOfGoalsCompleted += 1
        passed_checks.append("Program runs")
    else:
        failed_checks.append("Program runs")

# CHECK 2: Correct output
    if output == keyOutput:
        numberOfGoalsCompleted += 1
        passed_checks.append("Correct output")
    else:
        failed_checks.append("Correct output")

  
# CHECK 3: Required code exists
    numOfMatchingLines = 0

    for key in keyLinesOfCode:
        for line in linesOfCode:
            if key in line:
                numOfMatchingLines += 1
                break

    if numOfMatchingLines == len(keyLinesOfCode):
        numberOfGoalsCompleted += 1
        passed_checks.append("Required code present")
    else:
        failed_checks.append("Required code present")

  
# Cleaning Numbers

    grade = round((numberOfGoalsCompleted / numOfgoals) * 100, 2)

    return grade, output, passed_checks, failed_checks