import java.util.*;
class DirectedGraph {
    private int V; // 顶点数
    private LinkedList<Integer>[] adj; // 邻接表
    public DirectedGraph(int V) {
        this.V = V;
        adj = new LinkedList[V];
        for (int i = 0; i < V; i++) {
            adj[i] = new LinkedList<>();
        }
    }
    // 添加有向边 v -> w
    public void addEdge(int v, int w) {
        adj[v].add(w);
    }
    // 打印图
    public void printGraph() {
        for (int v = 0; v < V; v++) {
            System.out.print("Vertex " + v + ":");
            for (int w : adj[v]) {
                System.out.print(" " + w);
            }
            System.out.println();
        }
    }
    public static void main(String[] args) {
        DirectedGraph g = new DirectedGraph(5);
        g.addEdge(0, 1);
        g.addEdge(0, 4);
        g.addEdge(1, 2);
        g.addEdge(1, 3);
        g.addEdge(1, 4);
        g.addEdge(3, 2);
        g.addEdge(4, 3);
        g.printGraph();
    }
}
 
