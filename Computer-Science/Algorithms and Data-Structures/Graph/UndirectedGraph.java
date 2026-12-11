import java.util.*;//我们需要用链表来存储每个顶点相邻的顶点
class UndirectedGraph {
    private int V; // 顶点数
    private LinkedList<Integer>[] adj; // 邻接表，创建一个数组，这个数组中的每个位置都可以存放一个 Integer 类型的 LinkedList。
    public UndirectedGraph(int V) {
        this.V = V;//将传入的参数赋值给对象的成员变量，意思是把顶点数量保存到当前图对象中。
        adj = new LinkedList[V];//创建一个长度为 V 的数组
        for (int i = 0; i < V; i++) {
            adj[i] = new LinkedList<>();//为数组的每个位置创建一个新的空链表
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
            for (int w : adj[v]) {//这里使用的是 Java 的增强型 for 循环，他遍历当前顶点 v 的邻接链表中的所有元素
                System.out.print(" " + w);
            }
            System.out.println();
        }
    }
    public static void main(String[] args) {//创建图对象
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
