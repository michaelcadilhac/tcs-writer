## Reachability
P1. Fix a finite directed graph with source s.

P2. To certify that no path reaches a vertex, we will keep it outside a set that paths from s cannot leave.

Definition. A set is closed if it contains every successor of each of its vertices. Every closed set containing s contains all reachable vertices. Indeed, induct on path length, using closure on the last edge.

P3. Start with {s} and repeatedly add a missing successor of a vertex in the set. Return the set when there is no such successor. Each addition preserves reachability, by extending a path by one edge.

P4. We now give our result on reachability.

Theorem. The vertices reachable from s, including s, are computable.

Proof. The set grows strictly until it is closed. Finiteness gives termination and the two inclusions above give the result.
