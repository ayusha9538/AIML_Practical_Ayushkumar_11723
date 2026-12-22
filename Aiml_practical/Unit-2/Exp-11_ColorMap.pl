
%    Represent a Map-Coloring problem as a CSP and solve it using backtracking search


# Experiment 11: Represent the Map-Coloring problem in Prolog as a CSP and solve it using backtracking search.



color(black).
color(blue).
color(red).

diff(X,Y):-
    X \= Y.

map(A,B,C,D):-
    color(A),
    color(B),
    color(C),
    color(D),
    
    diff(A,C),
    diff(A,B),
    diff(B,C),
    diff(C,D),
    diff(B,D).
    