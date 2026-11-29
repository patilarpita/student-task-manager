create database student_task_manager;

use student_task_manager;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(50),
email varchar(50),
course_name varchar(100),
admission_date date
);

insert into students
(
    first_name,
    last_name,
    gender,
    mobile_number,
    email,
    course_name,
    admission_date
)
values
(
    'Arnavi',
    'Patil',
    'Female',
    '9270327978',
    'arnavi@gmail.com',
    'Python',
    curdate()
),
(
    'Priya',
    'Shinde',
    'Female',
    '9876543211',
    'priya@gmail.com',
    'Python',
    curdate()
),
(
    'Amit',
    'Jadhav',
    'Male',
    '9876543212',
    'amit@gmail.com',
    'Web Development',
    curdate()
),
(
    'Rahul',
    'Deshmukh',
    'Male',
    '9876543213',
    'rahul@gmail.com',
    'Java',
    curdate()
),
(
    'Sneha',
    'More',
    'Female',
    '9876543214',
    'sneha@gmail.com',
    'Data Science',
    curdate()
);

create table attendance
(
    attendance_id int primary key auto_increment,
    student_id int,
    attendance_date date,
    attendance_status varchar(20),
    remarks text,
    foreign key (student_id)
    references students(student_id)
);

create table tasks
(
    task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100,
    task_description text
);

create table student_tasks
(
    student_task_id int primary key auto_increment,
    student_id int,
    task_id int,
    marks_obtained int,
    submission_date date,
    submission_status varchar(50),
    remarks text,
    foreign key (student_id)
    references students(student_id),
    foreign key (task_id)
    references tasks(task_id)
);

create table users
(
  user_id int primary key auto_increment,
  username varchar(100),
  password varchar(100),
  full_name varchar(200)
);

insert into users (
	username,
    password,
    full_name
)
values
(
	'admin',
    '1234',
    'admin user'
    
);

show tables;




