% Student marks
marks(rahul, 90).
marks(amit, 65).
marks(riya, 30).
marks(akanksha, 85).

% Classification rules
topper(X) :-
    marks(X, M),
    M >= 85.

average(X) :-
    marks(X, M),
    M >= 40,
    M < 85.

fail(X) :-
    marks(X, M),
    M < 40.

#----OUTPUT----
# ?- topper(rahul).
# ?- average(amit).
# ?- fail(riya).
# ?- topper(akanksha).

# true.
# true.
# true.
# true.