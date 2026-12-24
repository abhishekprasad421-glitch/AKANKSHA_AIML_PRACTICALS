% Arithmetic
add(X, Y, Z) :- Z is X + Y.
subtract(X, Y, Z) :- Z is X - Y.
multiply(X, Y, Z) :- Z is X * Y.
divide(X, Y, Z) :- Y =\= 0, Z is X / Y.

% Factorial
fact(0, 1).
fact(N, F) :-
    N > 0,
    N1 is N - 1,
    fact(N1, F1),
    F is N * F1.

% Fibonacci
fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fib(N1, F1),
    fib(N2, F2),
    F is F1 + F2.

#---Output---
# ?- add(10, 5, X).
# ?- subtract(10, 5, X).
# ?- multiply(10, 5, X).
# ?- divide(10, 5, X).
# ?- fact(5, X).
# ?- fib(6, X).

# X = 15
# X = 5
# X = 50
# X = 2
# X = 120
# X = 8

