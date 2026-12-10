import java.util.*;
class UndirectedGraph {
    private int V; // 顶点数
    private LinkedList<Integer>[] adj; // 邻接表
    public UndirectedGraph(int V) {
        this.V = V;//将传入的参数赋值给对象的成员变量，意思是把顶点数量保存到当前图对象中。
        adj = new LinkedList[V];
        for (int i = 0; i < V; i++) {
            adj[i] = new LinkedList<>();//为当前数组位置创建一个新的空链表
        }
    }
    // 添加无向边
    public void addEdge(int v, int w) {
        adj[v].add(w);
        adj[w].add(v); // 无向图，两个方向都要加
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
        UndirectedGraph g = new UndirectedGraph(5);
        g.addEdge(0, 1);
        g.addEdge(0, 4);
        g.addEdge(1, 2);
        g.addEdge(1, 3);
        g.addEdge(1, 4);
        g.addEdge(2, 3);
        g.addEdge(3, 4);
        g.printGraph();
    }
}
