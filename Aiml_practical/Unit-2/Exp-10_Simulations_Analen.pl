%  Solve an optimization problem using Simulated Annealing to escape local optima


# Experiment 10: Implement Simulated Annealing in Prolog and compare its ability to escape local optima against plain Hill Climbing.





value(1,5).
value(2,8).
value(3,9).
value(4,8).
value(5,5).

anneal(X,Best) :-
    step(X,5,Best).

step(X,0,X).

step(X,T,Best) :-
    Y is X+1,
    value(X,V1),
    value(Y,V2),
    ( V2 > V1 ->
        Next = Y
    ;
        Next = X
    ),
    T1 is T-1,
    step(Next,T1,Best).

%anneal(1,Best).