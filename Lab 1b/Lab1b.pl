%Male facts
male(robert).
male(john).
male(david).
male(peter).
male(charlie).
male(bob).
male(edward).

%Female facts
female(linda).
female(mary).
female(helen).
female(susan).
female(alice).
female(diana).

%Parent facts: parent(Parent, Child)
parent(robert,john).
parent(robert,david).
parent(robert,peter).
parent(linda,john).
parent(linda,david).
parent(linda,peter).

%John and Mary's children
parent(john,alice).
parent(john,bob).
parent(mary,alice).
parent(mary,bob).

%David and Helen's children
parent(david,diana).
parent(david,charlie).
parent(helen,diana).
parent(helen,charlie).

%Peter and Susan's child
parent(susan,edward).
parent(peter,edward).

%Marriage facts: married(Husband, Wife)
married(robert,linda).
married(john,mary).
married(david,helen).
married(peter,susan).
married(bob,alice).


%Father
father(X,Y):-
    male(X),
    parent(X,Y).

%Mother
mother(X,Y):-
    female(X),
    parent(X,Y).

%Son
son(X,Y):-
    male(X),
    parent(Y,X).

%Daughter
daughter(X,Y):-
    female(X),
    parent(Y,X).

%Sibling
sibling(X,Y):-
    parent(P,X),
    parent(P,Y),
    X\=Y.

%Brother
brother(X,Y):-
    male(X),
    sibling(X,Y).

%Sister
sister(X,Y):-
    female(X),
    sibling(X,Y).

%Grandfather
grandfather(X,Y):-
    male(X),
    parent(X,Z),
    parent(Z,Y).

%Grandmother
grandmother(X,Y):-
    female(X),
    parent(X,Z),
    parent(Z,Y).

%Uncle
uncle(X,Y):-
    male(X),
    sibling(X,Z),
    parent(Z,Y).

%Aunt
aunt(X,Y):-
    female(X),
    sibling(X,Z),
    parent(Z,Y).

%cousin
cousin(X,Y):-
    parent(P1,X),
    parent(P2,Y),
    sibling(P1,P2),
    X\=Y.

%nephew
nephew(X,Y):-
    male(X),
    sibling(Y,Z),
    parent(Z,X).

%niece
niece(X,Y):-
    female(X),
    sibling(Y,Z),
    parent(Z,X).


%husband
husband(X,Y):-
    male(X),
    married(X,Y).

%wife
wife(X,Y):-
    female(X),
    married(Y,X).
