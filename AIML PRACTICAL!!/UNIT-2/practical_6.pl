% N Queens
queens(N, Solution) :-
    numlist(1,N,Columns),
    place(Columns,[],Solution).

% Place queens
place([],Solution,Solution).

place(Columns,Placed,Solution) :-
    select(C,Columns,Remaining),
    safe(C,Placed,1),
    place(Remaining,[C|Placed],Solution).

% Check safety
safe(_,[],_).

safe(C,[C1|Rest],D) :-
    abs(C-C1) =\= D,
    D1 is D+1,
    safe(C,Rest,D1).

#---------OUTPUT---------
# ?- queens(4, Solution).
#  Solution = [3,1,4,2].