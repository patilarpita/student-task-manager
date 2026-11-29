# Import Required Libraries
from flask import Flask, render_template, request, redirect, session
from db_config import get_database_connection

# Create Flask Application
app = Flask(__name__)

app.secret_key = 'student_task_manager'


# Add Student Page
@app.route('/add_students/', methods=['GET', 'POST'])
@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Check Form Submission
    if request.method == 'POST':

        # Get Student Details from Form
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        # Create Database Connection
        connection = get_database_connection()

        # Create Cursor Object
        cursor = connection.cursor()

        # SQL Insert Query
        query = """
            INSERT INTO students
            (first_name, last_name, gender, mobile_number,
             email, course_name)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        # Store Form Data in Tuple
        values = (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name
        )

        # Execute Insert Query
        cursor.execute(query, values)

        # Save Changes in Database
        connection.commit()

        # Close Cursor and Database Connection
        cursor.close()
        connection.close()

        # Redirect to Home Page
        return redirect('/')

    # Load Add Student HTML Page
    return render_template('add_students.html')


# Students List Page
@app.route('/students')
def students():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # SQL Select Query to Fetch All Students
    query = """
        SELECT * FROM students
        ORDER BY student_id DESC
    """

    # Execute Select Query
    cursor.execute(query)

    # Fetch All Student Records
    student_list = cursor.fetchall()

    # Close Cursor and Database Connection
    cursor.close()
    connection.close()

    # Display Students List Page with Student Data
    return render_template(
        'students.html',
        students=student_list
    )


# Edit Student Page
@app.route('/edit_students/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # Check Form Submission
    if request.method == 'POST':

        # Get Updated Student Details from Form
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        # SQL Update Query
        query = """
            UPDATE students
            SET
                first_name = %s,
                last_name = %s,
                gender = %s,
                mobile_number = %s,
                email = %s,
                course_name = %s
            WHERE student_id = %s
        """

        # Store Updated Data in Tuple
        values = (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name,
            student_id
        )

        # Execute Update Query
        cursor.execute(query, values)

        # Save Changes in Database
        connection.commit()

        # Close Cursor and Database Connection
        cursor.close()
        connection.close()

        # Redirect to Students List Page
        return redirect('/students')

    # Fetch Existing Student Data
    query = """
        SELECT * FROM students
        WHERE student_id = %s
    """

    # Execute Select Query Using Student ID
    cursor.execute(query, (student_id,))

    # Fetch Selected Student Record
    student = cursor.fetchone()

    # Close Cursor and Database Connection
    cursor.close()
    connection.close()

    # Load Edit Student HTML Page with Existing Data
    return render_template(
        'edit_students.html',
        student=student
    )


# Delete Student Route
@app.route('/delete_students/<int:student_id>')
def delete_student(student_id):

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor()

    # SQL Delete Query
    query = """
        DELETE FROM students
        WHERE student_id = %s
    """

    # Execute Delete Query Using Student ID
    cursor.execute(query, (student_id,))

    # Save Changes in Database
    connection.commit()

    # Close Cursor and Database Connection
    cursor.close()
    connection.close()

    # Redirect to Students List Page
    return redirect('/students')


# Attendance Page
@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # Check Form Submission
    if request.method == 'POST':

        # Get Attendance Form Data
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form['remarks']

        # SQL Insert Query
        query = """
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES (%s, %s, %s, %s)
        """

        # Execute Query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        # Save Changes in Database
        connection.commit()

        # Close Cursor and Connection
        cursor.close()
        connection.close()

        # Redirect to Attendance Page
        return redirect('/attendance')

    # Fetch All Students
    query = """
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """

    # Execute Query
    cursor.execute(query)

    # Fetch Students
    student_list = cursor.fetchall()

    # Close Cursor and Connection
    cursor.close()
    connection.close()

    # Load Attendance Page
    return render_template(
        'attendance.html',
        students=student_list
    )


# Attendance Report
@app.route("/attendance_report")
def attendance_report():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # SQL Query to Fetch Attendance Records
    query = """
        SELECT
            attendance.attendance_id,
            attendance.student_id,
            students.first_name,
            students.last_name,
            students.course_name,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks

        FROM attendance

        JOIN students
        ON attendance.student_id = students.student_id

        ORDER BY attendance.attendance_date DESC
    """

    # Execute SQL Query
    cursor.execute(query)

    # Fetch All Records
    attendances = cursor.fetchall()

    # Close Database Connection
    cursor.close()
    connection.close()

    # Return Attendance Report Page
    return render_template(
        "attendance_report.html",
        attendance_records=attendances
    )


# Add Task Page
@app.route('/add_task', methods=['GET', 'POST'])
def add_task():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Save Task
    if request.method == 'POST':

        # Get Form Data
        task_name = request.form['task_name']
        task_description = request.form['task_description']
        due_date = request.form['due_date']
        maximum_marks = request.form['maximum_marks']

        # Create Database Connection
        connection = get_database_connection()

        # Create Cursor Object
        cursor = connection.cursor()

        # SQL INSERT Query
        query = """
            INSERT INTO tasks
            (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
            VALUES
            (%s, %s, %s, %s)
        """

        # Execute Query
        cursor.execute(
            query,
            (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
        )

        # Save Changes
        connection.commit()

        # Close Connection
        cursor.close()
        connection.close()

        return redirect('/tasks')

    return render_template('add_task.html')


# Task List Page
@app.route('/tasks')
def tasks():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # SQL Query to Retrieve All Tasks
    query = """
        SELECT * FROM tasks
        ORDER BY task_id DESC
    """

    cursor.execute(query)

    # Fetch Tasks List
    task_list = cursor.fetchall()

    # Close Connection
    cursor.close()
    connection.close()

    # Load Page
    return render_template(
        'task.html',
        tasks=task_list
    )


# Assign Task to Student
@app.route('/assign_task', methods=['GET', 'POST'])
def assign_task():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Cursor Object
    cursor = connection.cursor(dictionary=True)

    # Save Assignment
    if request.method == 'POST':

        # Get Form Data
        student_id = request.form['student_id']
        task_id = request.form['task_id']
        submission_status = request.form['submission_status']
        marks_obtained = request.form['marks_obtained']
        remarks = request.form['remarks']

        # SQL INSERT Query
        query = """
            INSERT INTO student_tasks
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES
            (%s, %s, %s, %s, %s, CURDATE())
        """

        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )

        # Save Changes
        connection.commit()

        # Close Connection
        cursor.close()
        connection.close()

        # Redirect to Student Tasks Report Page
        return redirect('/student_tasks')

    # Fetch Students List
    cursor.execute("""
        SELECT * FROM students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    # Fetch Tasks List
    cursor.execute("""
        SELECT * FROM tasks
        ORDER BY task_name ASC
    """)

    task_list = cursor.fetchall()

    # Close Connection
    cursor.close()
    connection.close()

    # Load Page
    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )


# Student Task Report Page
@app.route('/student_task')
@app.route('/student_tasks')
def student_tasks():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Cursor Object
    cursor = connection.cursor(dictionary=True)

    # SQL Query with Multiple Tables
    query = """
        SELECT
            student_tasks.student_task_id,
            student_tasks.submission_status,
            student_tasks.marks_obtained,
            student_tasks.submission_date,
            student_tasks.remarks,

            students.first_name,
            students.last_name,

            tasks.task_name,
            tasks.maximum_marks

        FROM student_tasks

        INNER JOIN students
            ON student_tasks.student_id = students.student_id

        INNER JOIN tasks
            ON student_tasks.task_id = tasks.task_id

        ORDER BY student_tasks.student_task_id DESC
    """

    cursor.execute(query)

    # Fetch Records
    task_records = cursor.fetchall()

    # Close Connection
    cursor.close()
    connection.close()

    # Load Page
    return render_template(
        'student_task.html',
        task_records=task_records
    )


# Attendance Summary
@app.route('/attendance_summary')
def attendance_summary():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            attendance_date,

            COUNT(attendance_id) AS total_records,

            SUM(
                CASE
                    WHEN attendance_status = 'Present'
                    THEN 1
                    ELSE 0
                END
            ) AS total_present,

            SUM(
                CASE
                    WHEN attendance_status = 'Absent'
                    THEN 1
                    ELSE 0
                END
            ) AS total_absent,

            SUM(
                CASE
                    WHEN attendance_status = 'Leave'
                    THEN 1
                    ELSE 0
                END
            ) AS total_leave

        FROM attendance

        GROUP BY attendance_date

        ORDER BY attendance_date DESC
    """

    # Execute SQL Query
    cursor.execute(query)

    # Fetch All Records
    attendance_summary_records = cursor.fetchall()

    # Close Cursor and Connection
    cursor.close()
    connection.close()

    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    )


# Performance Report Page
@app.route('/performance_report')
def performance_report():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor(dictionary=True)

    # SQL Query with GROUP BY and Aggregate Functions
    query = """
        SELECT

            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_tasks.student_task_id) AS total_tasks,

            COALESCE(SUM(student_tasks.marks_obtained), 0) AS total_marks,

            COALESCE(AVG(student_tasks.marks_obtained), 0) AS average_marks,

            SUM(
                CASE
                    WHEN student_tasks.submission_status = 'Submitted'
                    THEN 1
                    ELSE 0
                END
            ) AS submitted_tasks

        FROM students

        LEFT JOIN student_tasks
            ON students.student_id = student_tasks.student_id

        GROUP BY
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
    """

    cursor.execute(query)

    # Fetch Report Data
    performance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    # Load Report Page
    return render_template(
        'performance_report.html',
        performance_report=performance_records
    )


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        # Create Database Connection
        connection = get_database_connection()

        # Create Cursor Object
        cursor = connection.cursor(dictionary=True, buffered=True)

        query = """
            SELECT * FROM users
            WHERE username = %s AND password = %s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        # Check if User is Authenticated
        if user:

            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            # If User Present in Session Redirect to the Dashboard
            return redirect('/')

        else:

            return render_template(
                'login.html',
                error="Invalid Username or Password"
            )

    return render_template(
        'login.html',
        error=None
    )


# Logout Route
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


# Dashboard Page (Home Page)
@app.route('/')
def home():

    # Check User Login
    if 'user_id' not in session:
        return redirect('/login')

    # Create Database Connection
    connection = get_database_connection()

    # Create Cursor Object
    cursor = connection.cursor()

    # Total Students
    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    total_students = cursor.fetchone()[0]

    # Total Tasks
    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
    )

    total_tasks = cursor.fetchone()[0]

    # Total Attendance Records
    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
    )

    total_attendance = cursor.fetchone()[0]

    # Total Task Assignments
    cursor.execute(
        "SELECT COUNT(*) FROM student_tasks"
    )

    total_assignments = cursor.fetchone()[0]

    # Close Connection
    cursor.close()
    connection.close()

    # Load Dashboard Page
    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )


# Run Flask Application
if __name__ == '__main__':
    app.run(debug=True)
