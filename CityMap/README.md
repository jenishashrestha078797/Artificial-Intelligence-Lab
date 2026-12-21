# Lab - City Map

## Theory

A city map can be represented using a graph in Prolog. Each location is treated as a node, and the roads between locations are treated as edges. Prolog uses facts and rules to define these connections and find routes between places using pathfinding techniques. The connected/2 facts record which places link together, the road/2 rules let you travel in either direction along those links, and the path/3 predicate automatically searches through the map to trace a valid route from start to destination.
