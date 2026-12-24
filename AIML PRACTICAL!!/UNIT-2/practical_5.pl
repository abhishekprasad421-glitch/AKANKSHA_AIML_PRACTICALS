% Available colors
color(red).
color(green).
color(blue).

% Adjacent regions
different(X,Y) :-
    X \= Y.

% Map coloring
map(WA, NT, SA, Q, NSW, V) :-

    color(WA),
    color(NT),
    color(SA),
    color(Q),
    color(NSW),
    color(V),

    different(WA,NT),
    different(WA,SA),
    different(NT,SA),
    different(NT,Q),
    different(SA,Q),
    different(SA,NSW),
    different(SA,V),
    different(Q,NSW),
    different(NSW,V).

    #---------OUTPUT---------

     # ?- map(WA,NT,SA,Q,NSW,V).
     # WA = red
     # NT = green
     # SA = blue
     # Q = red
     # NSW = green
     # V = red.