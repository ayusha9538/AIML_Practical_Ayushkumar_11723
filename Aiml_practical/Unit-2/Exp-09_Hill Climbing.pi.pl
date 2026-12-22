%    Implement Hill Climbing for optimization problems



Experiment 9: Implement the Hill Climbing Algorithm to find the optimum solution for a numerical optimization problem.



% F(X) = -X^2 + 6X 

value(1,5).
value(2,8).
value(3,9).
value(4,8).
value(5,5).

hill_climb(X,Best):-
    climb(X,Best).

climb(X,X):-
    \+ better(X,_).

climb(X,Best):-
    better(X,Y),
    climb(Y,Best).

better(X,Y):-
    value(X,V1),
    Y is X+1,
    value(Y,V2),
    V2 > V1.




% query -->   hill_climb(1,Best).