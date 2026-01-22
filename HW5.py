#Question 1: Prove Unique Minimum Spanning Tree When Unique Edge Weights.
'''
Since we know that both Prim's and Kruskal's algorithms can be used to find minimum spanning tree,
my example will use Kruskal's.

The objective is to create a minimum spanning tree for a graph G(V, E). Kruskal's algorithm sorts the edge weights
and appends them onto the minimum spanning tree if they do not cause a cycle.

Here is the graph:
A -1- B -2- C
|    /
3   /
|  4
| /
D -5- E

--Edge Weights Unique--
The minimum spanning tree could be:
A -1- B -2- C
|
3
|
|
D -5- E

In fact, it could only be this tree because the edge of weight 4 will always be greater than the edge of weight 3. This
means that the edge of 4 cannot replace the edge of weight 3 and the tree must be the same every time it is created.
The edges will always be added to a minimum spanning tree as follows: 1, 2, 3, 5. The edge of weight 4 cannot be added
because 4 would create a cycle and will always result in a greater cost spanning tree than the edge of 3 will create.

--Edge Weights Not Unique--
Replacing the edge weight of 4 with one of 3, suddenly 2 minimum spanning trees are possible to create.
A -1- B -2- C
|
3
|
|
D -5- E

A -1- B -2- C
     /
    /
   3
  /
D -5- E

Sorting the edge weights, the edges would be 1, 2, 3, 3, 5. The duplicate values (along with the fact that these duplicates
do not create a cycle) allow for a choice to be made on which edge to add to the minimum spanning tree. This is a choice that
is impossible when edge weights are unique values because a minimum edge weight cannot be replaced with a greater edge weight
that connects the same node -- doing so would result in a spanning tree that is not minimum.
'''

#Question 2: Show That a Where a Connected SubGraph is Intersected With The MST of The Whole Graph, That Intersection
#            is Part of The MST of The Connected SubGraph.
'''
Here is the graph (same as above):
A -1- B -2- C
|    /
3   /
|  4
| /
D -5- E

--Edge Weights Unique--
Since we know that unique edge weights result in a unique MST of the graph, let us start here.
MST of Whole Graph = 
A -1- B -2- C
|
3
|
|
D -5- E

Connected SubGraph:
A -1- B -2- C
     /
    /
   4
  /
D -5- E

Connected SubGraph Intersect Whole Graph MST:
A -1- B -2- C




D -5- E

Note: This intersection does not necessarily have to be connected.

Connected SubGraph MST:
A -1- B -2- C
     /
    /
   4
  /
D -5- E

Note: Happens to be every element of the subgraph.

With one full graph MST, it is shown that everything in the intersect of the connected subgraph to the whole graph's MST is in
the connected subgraph's MST. Now what if there are multiple MSTs for the whole graph?

--Edge Weights Not Unique--
Replacing the edge weight of 4 with one of 3, suddenly 2 minimum spanning trees are possible to create.
A -1- B -2- C
|
3
|
|
D -5- E

A -1- B -2- C
     /
    /
   3
  /
D -5- E

Connected SubGraph:
A -1- B -2- C
     /
    /
   3
  /
D -5- E

The intersect of the connected subgraph with the 2 minimum spanning trees of the whole graph should both result
in the whole intersect being in the connected subgraph's MST.

Connected SubGraph Intersect Whole Graph MST 1:
A -1- B -2- C




D -5- E

Note: This intersection does not necessarily have to be connected.

Connected SubGraph Intersect Whole Graph MST 2:
A -1- B -2- C
     /
    /
   3
  /
D -5- E

Note: Same as the connected subgraph.

Connected SubGraph MST:
A -1- B -2- C
     /
    /
   3
  /
D -5- E

Note: Happens to be every element of the subgraph.

With multiple full graph MSTs, it is shown that everything in the intersect of the connected subgraph to the whole graph's MST is in
the connected subgraph's MST.

This is easily proven to always be true because the connected subgraph's MST will follow the same edge weights between vertices that
are determined to be the minimum in the full graph -- so long as those edges are in the connected subgraph -> This means that every edge
that the connected subgraph has in common with the full graph's MST will be chosen for a subset of (could be the same as) the connected
subgraph's MST. The only way for the subgraph's MST to not include any edges from the full graph's MST is if the subgraph does not contain
any of the edges from the full graph's MST -> their intersect is nothing, maintaining the argument that their intersect will always be used.
'''

#Question 3: Rank Users in Social Media by Influence
'''
The algorithm would be created using pagerank principles. Random walk the graph and have the value of each vertex be the
summation of the value of each set of (in-edge vertex's value / in-edge vertex's out-edge count). This would stop the
social media users from creating new accounts to artificially make themselves more famous. The random walk would avoid
all disconnected vertices from not being discovered.

The assumption is that the vertices of the graph represent users and the edges of the graph are directed, meaning the user
follows user2 (user -> user2).
'''

#Question 4: Greedy MaxFlow
'''
Complexity:
		Assuming that all vertices can be reached from the source, the greedy max flow algorithm runs through every
	edge of the graph from the vertex to the destination. This makes the program O(VE). V = Vertices, E = Edges.

Assumptions:
		The idea is to follow the largest "pipes" recursively from source S to destination T. This algorithm assumes
	that the source can fill all the pipes running out directly from it and that the graph has each vertex's outedges
	ordered from maximum size edge weights to least size edge weights (sorted, largest to smallest). Another assumption
	is that the source has connecting paths to the destination (technically, the max flow would be 0 for disconnected
	sources and destinations and this is what this algorithm would find).

	This assumes that all vertices can be reached from the source and all vertices can reach the destination.

Proof of Non-Correctness:
		This greedy algorithm for max flow will often get the right answer given the assumptions. The
	algorithm was tested on the graph from the max flow slides in class. The correct answer of 12 max
	flow was found using the greedy algorithm. The graph below should result in a max flow of 4 and the
	algorithm gets 1. This alone shows that the algorithm is not always correct.

	S -5->B -3->T
	|      \    ^
	4       5   |
	|        \  1
    ''       '' |
	A -2->D -2->C
'''
'''Idea to Follow The Largest "Pipes" Recursively From Source S to Destination T'''
#O(VE). V = Vertices, E = Edges.
def GreedyMaxFlow(Graph, Vertex = "S", Incoming = 9999, MaxFlow = 0): #Graph From Class Slides

	#Start From Source, End in Terminal
	if Vertex != "T":
		RemainingToSend = Incoming
		#O(e). e = Number of Edges From This Vertex
		for Edge in range(len(Graph[Vertex][0])):
			if RemainingToSend > 0:
				#Check if Remaining Capacity of Edge is Greater Than or Equal to RemainingToSend
				if Graph[Vertex][0][Edge] - Graph[Vertex][2][Edge] >= RemainingToSend:
					#Send as Capacity Down The Edge
					Sending = RemainingToSend
					RemainingToSend = 0

				#Check if Remaining Capacity of Edge is Less Than RemainingToSend
				else:
					Sending = Graph[Vertex][0][Edge] - Graph[Vertex][2][Edge]
					RemainingToSend -= (Graph[Vertex][0][Edge] - Graph[Vertex][2][Edge])

				#Recurse to The Next Vertex
				Graph[Vertex][2][Edge] += Sending
				MaxFlow = GreedyMaxFlow(Graph, Graph[Vertex][1][Edge], Sending, MaxFlow) #O(VE). V = Vertices, E = Edges.

	#Flow Reaching The Terminal Location Increases MaxFlow
	else:
		MaxFlow += Incoming

	return MaxFlow

def main():

	#Question 1-3 Done at Top of File.

	#Question 4: Greedy MaxFlow
	'''Idea to Follow The Largest "Pipes" Recursively From Source S to Destination T'''
	#Graph From Class Slides
	Graph = {
		"S": [[6, 5, 4], ["A", "C", "B"], [0, 0, 0]],
		"A": [[8, 2], ["D", "E"], [0, 0]],
		"B": [[1], ["E"], [0]],
		"C": [[8], ["F"], [0]],
		"D": [[5, 3], ["T", "C"], [0, 0]],
		"E": [[2], ["D"], [0]],
		"F": [[7, 3], ["T", "E"], [0, 0]],
		"T": []
	}
	MaxFlow = GreedyMaxFlow(Graph)
	print("True Max Flow For This Graph From Lecture Slides = 12")
	print(f"Greedy Max Flow = {MaxFlow}")

	Graph = {
		"S": [[5, 4], ["B", "A"], [0, 0]],
		"A": [[2], ["D"], [0]],
		"B": [[5, 3], ["C", "T"], [0, 0]],
		"C": [[1], ["T"], [0]],
		"D": [[2], ["C"], [0]],
		"T": []
	}
	MaxFlow = GreedyMaxFlow(Graph)
	print("True Max Flow For The Graph Described in 'Proof of Correctness' For Question 4 = 4")
	print(f"Greedy Max Flow = {MaxFlow}")

main()