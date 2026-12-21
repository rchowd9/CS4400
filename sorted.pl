% Base case: empty list is sorted
sorted([]).

% Base case: single-element list is sorted
sorted([X]).

% Recursive case: compare first two elements, then recurse on the rest
sorted([X, Y | Tail]) :-
    X =< Y,
    sorted([Y | Tail]).
