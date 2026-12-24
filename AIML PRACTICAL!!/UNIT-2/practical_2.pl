% Graph with costs
edge(a,b,2).
edge(a,c,4).
edge(b,d,3).
edge(c,d,1).
edge(d,g,2).
edge(c,g,7).

% Heuristic values
h(a,5).
h(b,3).
h(c,4).
h(d,2).
h(g,0).

astar(Start,Goal,Path,Cost) :-
    h(Start,H),
    astar_search([[H,0,[Start]]],Goal,Path,Cost).

astar_search([[_,Cost,[Goal|T]]|_],
             Goal,Path,Cost) :-
    reverse([Goal|T],Path).

astar_search([[_,G,[Node|T]]|Rest],
             Goal,Path,Cost) :-
    findall([F,NewG,[Next,Node|T]],
       (edge(Node,Next,C),
        \+ member(Next,[Node|T]),
        NewG is G+C,
        h(Next,H),
        F is NewG+H),
       Children),
    append(Rest,Children,All),
    sort(All,Sorted),
    astar_search(Sorted,Goal,Path,Cost).


#----OUTPUT--------
# ?- astar(a,g,Path,Cost).
# Path = [a,b,d,g]
# Cost = 7.