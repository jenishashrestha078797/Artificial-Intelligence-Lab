
% Knowledge Base 1:Facts
% Scenario: College Library

book(python).
book(ai).
book(dataStructure).
member(reeva).
member(bikash).
member(priya).

libraryOpen.

% Knowledge Base 2:Facts and Rules
% Scenario: Reading Habit

freetime(reeva).
likesreading(bikash).
likesreading(reeva) :- freetime(reeva).
borrowsbook(reeva) :- likesreading(reeva).
borrowsbook(bikash) :- likesreading(bikash).

%Knowledge Base 3
hasIdCard(reeva).
hasPass(priya).
entersStudyRoom(reeva) :-
    member(reeva),
    hasIdCard(reeva).
entersStudyRoom(priya) :-
    member(priya),
    hasIdCard(priya).
entersStudyRoom(priya) :-
    member(priya),
    hasPass(priya).

%Knowledge Base 4
borrowed(reeva, python).
borrowed(bikash, ai).
borrowed(priya, ai).
borrowed(reeva, dataStructure).

% Knowledge Base 5 (Variables in Rules)
readsSameBook(X, Y) :-
    borrowed(X, Z),
    borrowed(Y, Z).
