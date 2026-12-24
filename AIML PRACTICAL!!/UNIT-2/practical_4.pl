% Objective function
value(X,Y) :-
    Y is -(X-5)*(X-5)+25.

% Simulated Annealing
anneal(X,0,_,X) :- !.

anneal(X,N,T,Best) :-
    random_between(-1,1,Step),
    Next is X+Step,
    value(X,Y1),
    value(Next,Y2),
    ( Y2 >= Y1 ->
        New = Next
    ;
        random_float(R),
        P is exp((Y2-Y1)/T),
        (R < P -> New = Next ; New = X)
    ),
    N1 is N-1,
    T1 is T*0.9,
    anneal(New,N1,T1,Best).

    #---------OUTPUT---------
    # ?- set_random(seed(10)),
    #   anneal(0,20,10,Best).
    # Best = 5.