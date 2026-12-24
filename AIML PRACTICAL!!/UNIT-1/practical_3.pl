% Append
append_list([], L, L).
append_list([H|T], L, [H|R]) :-
    append_list(T, L, R).

% Reverse
reverse_list([], []).
reverse_list([H|T], R) :-
    reverse_list(T, RT),
    append_list(RT, [H], R).

% Member Search
search(X, [X|_]).
search(X, [_|T]) :-
    search(X, T).

% Length
list_length([], 0).
list_length([_|T], N) :-
    list_length(T, N1),
    N is N1 + 1.


 #----OUTPUT----
 # ?- append_list([1,2], [3,4], X).
 # ?- reverse_list([1,2,3], X).
 # ?- search(2, [1,2,3]).
 # ?- list_length([1,2,3,4], X).

 # X = [1,2,3,4]

# X = [3,2,1]

#true.

# X = 4
