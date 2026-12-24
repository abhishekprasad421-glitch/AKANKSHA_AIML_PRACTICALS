% Graph
edge(a,b).
edge(a,c).
edge(b,d).
edge(c,e).
edge(d,g).
edge(e,g).

% Heuristic values
h(a,6).
h(b,4).
h(c,2).
h(d,3).
h(e,1).
h(g,0).

% Greedy Best First Search
greedy(Start, Goal, Path) :-
    search([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

search([[Goal|T]|_], Goal, [Goal|T]).

search([[Node|T]|Rest], Goal, Path) :-
    findall(H-[Next,Node|T],
       (edge(Node,Next),
        \+ member(Next,[Node|T]),
        h(Next,H)),
       Children),
    sort(Children, Sorted),
    extract_paths(Sorted, NewPaths),
    append(Rest, NewPaths, Queue),
    search(Queue, Goal, Path).

extract_paths([], []).
extract_paths([_-P|T], [P|R]) :-
    extract_paths(T,R).

#--------OUTPUT---------
# ?- greedy(a,g,Path).
# Path = [a,c,e,g].