import java.util.*;
class Edge {
    int u, v, weight;
    Edge(int u, int v, int weight) {
        this.u = u;
        this.v = v;
        this.weight = weight;
    }
}
public class PrimMST {
    static final int V = 5;
    public static void prim(List<Edge> edges) {
        // 构建邻接表
        List<List<Edge>> graph = new ArrayList<>();
        for (int i = 0; i < V; i++) {//这个循环创建 V 个空列表。
            graph.add(new ArrayList<>());
        }
        // 把边加入邻接表,无向图：边存两次
        for (Edge e : edges) {
            graph.get(e.u).add(e);
            graph.get(e.v).add(new Edge(e.v, e.u, e.weight));
        }
        boolean[] visited = new boolean[V];//创建一个布尔数组，记录每个顶点是否已经加入 MST。
        PriorityQueue<Edge> pq =new PriorityQueue<>(Comparator.comparingInt(e -> e.weight));//它会按照指定的优先级，优先取出最小权重的边
        // 从 0 号顶点开始
        visited[0] = true;
        pq.addAll(graph.get(0));
        int totalWeight = 0;
        System.out.println("Prim MST edges:");
        while (!pq.isEmpty()) {
            Edge e = pq.poll();//取出权重最小的边
            if (visited[e.v]) continue;
            visited[e.v] = true;
            totalWeight += e.weight;
            System.out.println(e.u + " - " + e.v + " : " + e.weight);
            for (Edge next : graph.get(e.v)) {//遍历刚刚加入 MST 的顶点的所有邻接边
                if (!visited[next.v]) {
                    pq.add(next);
                }
            }
        }
        System.out.println("Total weight = " + totalWeight);
    }
    public static void main(String[] args) {
        List<Edge> edges = new ArrayList<>();
        edges.add(new Edge(0, 1, 1));
        edges.add(new Edge(0, 2, 4));
        edges.add(new Edge(0, 3, 3));
        edges.add(new Edge(1, 3, 2));
        edges.add(new Edge(2, 3, 5));
        edges.add(new Edge(3, 4, 7));
        prim(edges);
    }
}
