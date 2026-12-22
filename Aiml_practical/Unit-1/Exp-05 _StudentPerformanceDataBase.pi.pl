% Classify students as topper, average, and fail using rule-based reasoning

# Experiment 5: Create a Prolog program for Student Performance Analysis that identifies toppers, average performers, and failed students using rules.



marks(abhay,89).
marks(ayush,99.9).
marks(ay_shi,95).
marks(ankush,2).
marks(vicky,92).
marks(rahul,45).
marks(yug,67).

% rules 
topper(Student):-
    marks(Student,Marks),Marks >= 85.
average(Student):-
    marks(Student,Marks),Marks < 85,Marks >= 40.
brilliant_student(Student):-
    marks(Student,Marks),Marks >= 95.
failure(Student):-
    marks(Student,Marks),Marks < 18.


    

% Query --> failure(ankush),brilliant_student(ayush),average(rahul).