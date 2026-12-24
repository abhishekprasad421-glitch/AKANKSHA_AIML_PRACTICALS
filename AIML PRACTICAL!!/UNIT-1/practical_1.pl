% Facts
student(rahul).
student(akanksha).

course(python).
course(java).

enrolled(rahul, python).
enrolled(akanksha, java).

% Rules
studies(X, Y) :- enrolled(X, Y).

% Queries
% ?- student(rahul).
% ?- enrolled(akanksha, java).
% ?- studies(rahul, python).

#----OUTPUT----

#?- student(rahul).
#true.

#?- enrolled(akanksha, java).
#true.

#?- studies(rahul, python).
#true.

#?- enrolled(rahul, java).
#false.