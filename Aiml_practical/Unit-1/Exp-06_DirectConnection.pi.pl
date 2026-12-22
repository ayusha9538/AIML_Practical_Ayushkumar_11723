% Implement Breadth-First Search (BFS) to find the shortest path in a graph


# Experiment 6: Implement a graph traversal algorithm using Breadth-First Search (BFS) in Prolog to find the shortest path between two nodes.




road(delhi,agra).
road(agra,gwalior).
road(gwalior,bhopal).
road(bhopal,jaipur).
road(jaipur,ajmer).
road(delhi,jaipur).

route(X,Y):-
    road(X,Y).


% query for that for check true and false route(dehli,agra) --> true
% query for check route route(delhi,Y) --> it gives agra and jaipur


% indirect conection

route(X,Y):-
    road(X,Z),travel(Z,Y).




%  query --> route(delhi,City)