% Graph edges
edge(a, b).
edge(a, c).
edge(b, d).
edge(c, e).
edge(d, f).
edge(e, f).

% Undirected connection
connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).

% BFS
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).

bfs_queue([Path|Queue], Goal, Result) :-
    Path = [Node|_],
    findall(
        [Next|Path],
        (connected(Node, Next),
         \+ member(Next, Path)),
        NewPaths
    ),
    append(Queue, NewPaths, NewQueue),
    bfs_queue(NewQueue, Goal, Result).


    #------OUTPUT---------
    # ?- bfs(a, f, Path).
    # Path = [a, b, d, f].