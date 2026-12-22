%      Perform append, reverse, member search, and list length operations

# Experiment 3: Write a Prolog program to perform list manipulation operations (appending two lists, reversing a list, and searching for an element).



mylist([1,2,3,4,5]).
append([],L,L).
append([H|T],L,[H|R]):-
    append(T,L,R).



% query --> mylist(X),append([1,2], [3,4,5], X)