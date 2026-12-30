-- UPGRADE COMPUTER EDUCATION - MYSQL JOINS PRACTICAL
-- Unique Database Name: elearning_si_2026
-- Column Naming Convention: <column_name>_SI

-- 1. CREATE AND SELECT DATABASE
CREATE DATABASE IF NOT EXISTS elearning_si_2026;
USE elearning_si_2026;
/*
-- 2. CREATE STUDENTS TABLE
CREATE TABLE IF NOT EXISTS Students_SI (
    student_id_SI INT AUTO_INCREMENT PRIMARY KEY,
    student_name_SI VARCHAR(60) NOT NULL,
    gender_SI VARCHAR(10),
    city_SI VARCHAR(50),
    age_SI INT
) AUTO_INCREMENT = 100;

-- 3. CREATE COURSES TABLE
CREATE TABLE IF NOT EXISTS Courses_SI (
    course_id_SI INT AUTO_INCREMENT PRIMARY KEY,
    course_name_SI VARCHAR(60) NOT NULL,
    duration_months_SI INT,
    course_fee_SI DECIMAL(10,2)
) AUTO_INCREMENT = 1000;

-- 4. CREATE ENROLLMENTS TABLE
CREATE TABLE IF NOT EXISTS Enrollments_SI (
    enrollment_id_SI INT AUTO_INCREMENT PRIMARY KEY,
    student_id_SI INT,
    course_id_SI INT,
    enrollment_date_SI DATE,
    FOREIGN KEY (student_id_SI) REFERENCES Students_SI(student_id_SI),
    FOREIGN KEY (course_id_SI) REFERENCES Courses_SI(course_id_SI)
) AUTO_INCREMENT = 5000;

-- 5. CREATE EMPLOYEES TABLE (Self-referencing FK for hierarchy / SELF JOIN)
CREATE TABLE IF NOT EXISTS Employees_SI (
    employee_id_SI INT AUTO_INCREMENT PRIMARY KEY,
    employee_name_SI VARCHAR(60),
    designation_SI VARCHAR(50),
    manager_id_SI INT,
    FOREIGN KEY (manager_id_SI) REFERENCES Employees_SI(employee_id_SI)
) AUTO_INCREMENT = 1;
*/
/*
-- 6. INSERT 20 STUDENT RECORDS (IDs will be 100 to 119)
INSERT INTO Students_SI (student_name_SI, gender_SI, city_SI, age_SI) VALUES
('Aarav Patil', 'Male', 'Malegaon', 20),    
('Sara Khan', 'Female', 'Malegaon', 19),       
('Rahul More', 'Male', 'Nashik', 21),         
('Ayesha Shaikh', 'Female', 'Malegaon', 20),   
('Rohan Deshmukh', 'Male', 'Dhule', 22),       
('Fatima Ansari', 'Female', 'Malegaon', 19),   
('Aditya Jadhav', 'Male', 'Nashik', 20),      
('Zoya Khan', 'Female', 'Dhule', 21),        
('Karan Patil', 'Male', 'Malegaon', 22),      
('Sana Shaikh', 'Female', 'Nashik', 20),       
('Imran Ansari', 'Male', 'Malegaon', 23),      
('Priya More', 'Female', 'Dhule', 19),       
('Sameer Khan', 'Male', 'Malegaon', 21),     
('Neha Patil', 'Female', 'Nashik', 20),       
('Arman Shaikh', 'Male', 'Malegaon', 22),     
('Pooja Jadhav', 'Female', 'Dhule', 21),       
('Danish Ansari', 'Male', 'Malegaon', 19),    
('Riya Deshmukh', 'Female', 'Nashik', 20),    
('Faizan Khan', 'Male', 'Dhule', 22),          
('Anjali More', 'Female', 'Malegaon', 21);     

-- 7. INSERT 5 COURSE RECORDS (IDs will be 1000 to 1004)
INSERT INTO Courses_SI (course_name_SI, duration_months_SI, course_fee_SI) VALUES
('Java Programing', 4, 9000.00),  
('Big Data Analyst', 8, 11000.00),     
('Game Development', 8, 15000.00),  
('Network Designing', 4, 7000.00),    
('Hybrid Marketing', 3, 6000.00);    

-- 8. INSERT 15 ENROLLMENT RECORDS (IDs will be 5000 to 5014, mapped to 100..112 & 1000..1004)
INSERT INTO Enrollments_SI (student_id_SI, course_id_SI, enrollment_date_SI) VALUES
(100, 1000, '2026-01-05'), 
(100, 1001, '2026-01-10'), 
(101, 1002, '2026-01-06'), 
(102, 1000, '2026-01-07'), 
(103, 1003, '2026-01-08'), 
(104, 1004, '2026-01-09'), 
(105, 1001, '2026-01-11'), 
(106, 1002, '2026-01-12'),
(106, 1000, '2026-01-15'),
(107, 1003, '2026-01-13'), 
(108, 1004, '2026-01-14'), 
(109, 1000, '2026-01-16'), 
(110, 1001, '2026-01-17'), 
(111, 1002, '2026-01-18'),
(112, 1004, '2026-01-19'); 

-- 9. INSERT 8 EMPLOYEE RECORDS (IDs will be 1 to 8)
INSERT INTO Employees_SI (employee_name_SI, designation_SI, manager_id_SI) VALUES
('Ahmed Shaikh', 'Director', NULL),             
('Imran Khan', 'Academic Manager', 1),           
('Shoaib Ansari', 'Programming Trainer', 2),     
('Rizwan Patel', 'Data Analytics Trainer', 2),    
('Sameer Shaikh', 'Marketing Manager', 1),        
('Arif Khan', 'Digital Marketing Trainer', 5),      
('Salman Ansari', 'Counsellor', 2),            
('Nadeem Shaikh', 'Lab Assistant', 2);         
*/
-- 10. DISPLAY ALL TABLE RECORDS
SELECT * FROM Students_SI;
SELECT * FROM Courses_SI;
SELECT * FROM Enrollments_SI;
-- SELECT * FROM Employees_SI;

--                   AGGREGATIONS                --

/*
SELECT COUNT(*) AS Total_Students FROM Students_SI;
SELECT MAX(age_SI) AS Oldest_Student, MIN(age_SI) AS Youngest_Students, ROUND(AVG(age_SI),2) AS Avg_Age FROM Students_SI;
SELECT city_SI, COUNT(*) AS City_Count FROM Students_SI
GROUP BY city_SI;
SELECT gender_SI, COUNT(*) AS Total FROM Students_SI
GROUP BY gender_SI;

SELECT COUNT(*) AS Total_Courses FROM Courses_SI; 
SELECT MAX(course_fee_SI) AS Most_Expensive_Course, MIN(course_fee_SI) AS Cheapest_Course, ROUND(AVG(course_fee_SI),2) AS Avg_rate_of_Courses FROM Courses_SI;
SELECT MAX(duration_months_SI) AS Longest_Duration, MIN(duration_months_SI) AS Shortest_Duration FROM Courses_SI;
ORDER BY course_fee_SI DESC 
limit 3;

SELECT COUNT(*) AS Total_Enrollments FROM Enrollments_SI;
SELECT student_id_SI AS FCFS_Shortlisted FROM Enrollments_SI
ORDER BY student_id_SI
LIMIT 5;
SELECT enrollment_date_SI AS Late_Enrol_Dates FROM Enrollments_SI
ORDER BY enrollment_date_SI DESC
LIMIT 3

SELECT COUNT(*) AS Total_EMP FROM Employees_SI;
SELECT COUNT(*) AS emp_without_id FROM Employees_SI
WHERE manager_id_SI IS NULL;
SELECT employee_name_SI, manager_id_SI AS highest_manager_ID
FROM Employees_SI 
WHERE manager_id_SI = (SELECT MAX(manager_id_SI) FROM Employees_SI);
*/
--                      JOINING                      --
/*
-- 12. INNER JOIN: STUDENTS WITH ENROLLMENT DETAILS SELECT (Single Level Joining)
SELECT s.student_name_SI, s.city_SI, e.course_id_SI, e.enrollment_date_SI
FROM Students_SI as s
INNER JOIN Enrollments_SI as e
ON s.student_id_SI=e.student_id_SI;

-- 13. INNER JOIN: STUDENTS WITH COURSE NAMES
SELECT s.student_name_SI, s.city_SI, e.course_id_SI, c.course_name_SI, e.enrollment_date_SI
FROM Students_SI as s
INNER JOIN Enrollments_SI as e
ON s.student_id_SI=e.student_id_SI
INNER JOIN Courses_SI as c
ON e.course_id_SI=c.course_id_SI;

-- 14. LEFT JOIN: ALL STUDENTS WITH THEIR COURSES
SELECT s.student_id_SI, s.student_name_SI, c.course_id_SI
FROM Students_SI s 
LEFT JOIN Enrollments_SI e
ON s.student_id_SI = e.student_id_SI
LEFT JOIN Courses_SI c    
ON e.course_id_SI = c.course_id_SI;
*/
-- 15. LEFT JOIN: STUDENTS WITHOUT ENROLLMENT
SELECT s.student_id, s.student_name
FROM Students_SI as s 
LEFT JOIN Enrollments as e    
ON s.student_id = e.student_id 
WHERE e.enrollment_id IS NULL;








