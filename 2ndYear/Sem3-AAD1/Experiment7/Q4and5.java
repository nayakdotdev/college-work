// Given the adjacency matrix representation of an Undirected graph, construct
// the adjacency list representation of the graph.

// Write a method to add edges to a graph, considering the given adjacency list
// representation of the graph. Note: It is an extension to Que-4.

import java.util.ArrayList;
class Q4and5{
    void adjacencyList(int matrix[][]){
        int n=matrix.length;
        for(int i=0;i<n;i++){
            System.out.print(i+" -> ");
            for(int j=0;j<n;j++){
                if(matrix[i][j]==1)
                    System.out.print(j+" ");
            }
            System.out.println();
        }
    }
    void addEdge(ArrayList<Integer> adj[],int u,int v){
        adj[u].add(v);
        adj[v].add(u);
    }
    void main(){
        Q4and5 ob=new Q4and5();
        int a[][]={
            {0,1,1,0},
            {1,0,1,1},
            {1,1,0,0},
            {0,1,0,0}
        };
        System.out.println("Q4: Adjacency List");
        ob.adjacencyList(a);
        System.out.println("\nQ5: After Adding Edge");
        int n=4;
        @SuppressWarnings("unchecked")
        ArrayList<Integer> adj[]=new ArrayList[n];
        for(int i=0;i<n;i++)
            adj[i]=new ArrayList<>();
        ob.addEdge(adj,0,3);
        for(int i=0;i<n;i++)
            System.out.println(i+" -> "+adj[i]);
    }
}