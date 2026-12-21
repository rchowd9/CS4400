% =====================
% Facts (base knowledge)
% =====================

% British citizens by birth
british_citizen(bob).
british_citizen(anna).

% British citizens by descent
british_citizen(john) :- parent_of(john, anna).

% British citizens by marriage
british_citizen(mary) :- married_to(mary, bob).

% =====================
% Rules
% =====================

% Rule: If X is a parent of a British citizen, X is also a British citizen
british_citizen(X) :- parent_of(X, Y), british_citizen(Y).

% Rule: If X is married to a British citizen, X is also a British citizen
british_citizen(X) :- married_to(X, Y), british_citizen(Y).

% Rule: If X is a child of a British citizen and X is under 18, X is a British citizen
british_citizen(X) :- child_of(X, Y), british_citizen(Y), under_18(X).

% =====================
% Auxiliary predicates
% =====================

% Parent-of relation (facts)
parent_of(anna, alice).
parent_of(bob, mary).

% Marriage relation (facts)
married_to(mary, bob).

% Under 18 predicate (facts)
under_18(alice).
under_18(lucy).

% =====================
% Example queries
% =====================
% ?- british_citizen(X).
% ?- british_citizen(X), write(X), write(' is a British citizen.').
