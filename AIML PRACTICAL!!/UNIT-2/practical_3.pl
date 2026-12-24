% Objective function
value(X,Y) :-
    Y is -(X-5)*(X-5)+25.

% Hill Climbing
hill(X,Best) :-
    X1 is X+1,
    X2 is X-1,
    value(X,Y),
    value(X1,Y1),
    value(X2,Y2),
    (Y1 > Y ->
        hill(X1,Best)
    ;
     Y2 > Y ->
        hill(X2,Best)
    ;
        Best = X
    ).

    #--------OUTPUT---------
    # ?- hill(0,Best).
    # Best = 5.
    