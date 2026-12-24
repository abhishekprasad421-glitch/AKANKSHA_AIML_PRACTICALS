% Timetable facts
timetable(monday, java, rahul, room101).
timetable(tuesday, python, amit, room102).
timetable(wednesday, aiml, priya, room103).
timetable(thursday, dsa, rahul, room104).

% Find subject
subject(Day, Subject) :-
    timetable(Day, Subject, _, _).

% Find faculty
faculty(Subject, Teacher) :-
    timetable(_, Subject, Teacher, _).

% Find classroom
classroom(Subject, Room) :-
    timetable(_, Subject, _, Room).

    #----OUTPUT----
# ?- subject(monday, X).
# ?- faculty(python, X).
# ?- classroom(aiml, X).
# ?- timetable(tuesday, python, amit, X).

# X = java

# X = amit

# X = room103

# X = room102