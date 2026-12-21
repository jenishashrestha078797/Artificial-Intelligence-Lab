
% Kathmandu Valley City Map using Prolog

% Direct connections between places
connected(kathmandu, balaju).
connected(kathmandu, kalanki).
connected(balaju, gongabu).
connected(balaju, samakhusi).
connected(gongabu, budhanilkantha).
connected(samakhusi, maharajgunj).
connected(maharajgunj, chabahil).
connected(kalanki, balkhu).
connected(balkhu, kirtipur).
connected(kirtipur, patan).
connected(patan, jawalakhel).
connected(jawalakhel, satdobato).

% Roads are bidirectional
road(X, Y) :- connected(X, Y).

road(X, Y) :- connected(Y, X).

% Find a path between two places
path(Start, Destination, Path) :-
    travel(Start, Destination, [Start], ReversePath),
    reverse(ReversePath, Path).

% Destination reached
travel(X, Y, Visited, [Y|Visited]) :-
    road(X, Y),
    \+ member(Y, Visited).

% Search through places
travel(X, Y, Visited, Path) :-
    road(X, Z),
    \+ member(Z, Visited),
    travel(Z, Y, [Z|Visited], Path).
