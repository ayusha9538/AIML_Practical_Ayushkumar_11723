% Implement arithmetic operations, Factorial, and Fibonacci Series using recursion


fact(0,1).
fact(N,F):-
    N > 0,
    N1 is N - 1,
    fact(N1,F1),
    F is N * F1.             






% query --> fact(5,F1)