% Base case: both lists empty
perm([], []).

% Recursive case: match head, then check rest
perm([H|T], [H|T2]) :-
    perm(T, T2).

% If lengths differ, not a permutation
perm(_, _) :-
    \+ same_length(_, _).

% Helper: same length check
same_length([], []).
same_length([_|T1], [_|T2]) :-
    same_length(T1, T2).
