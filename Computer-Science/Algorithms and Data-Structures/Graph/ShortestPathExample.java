import java.util.*;
// 有向边
class DirectedEdge {
    private final int from;
    private final int to;
    private final double weight;
    public DirectedEdge(int from, int to, double weight) {
        this.from = from;
        this.to = to;
        this.weight = weight;
    }
    public int from() { return from; }
    public int to() { return to; }
    public double weight() { return weight; }
    public String toString() {
        return from + "->" + to + " " + weight;
    }
}
// 加权有向图
class EdgeWeightedDigraph {
    private final int V;
    private int E;
    private List<DirectedEdge>[] adj;
    public EdgeWeightedDigraph(int V) {
        this.V = V;
        this.E = 0;
        adj = (List<DirectedEdge>[]) new List[V];
        for (int v = 0; v < V; v++) adj[v] = new ArrayList<>();
    }
    public void addEdge(DirectedEdge e) {
        adj[e.from()].add(e);
        E++;
    }
    public Iterable<DirectedEdge> adj(int v) { return adj[v]; }
    public int V() { return V; }
    public int E() { return E; }
}
// 索引最小优先队列
class IndexMinPQ {
    private PriorityQueue<Integer> pq;
    private Map<Integer, Double> distMap;
    public IndexMinPQ() {
        distMap = new HashMap<>();
        pq = new PriorityQueue<>(Comparator.comparingDouble(distMap::get));
    }
    public void insert(int v, double dist) {
        distMap.put(v, dist);
        pq.add(v);
    }
    public boolean contains(int v) { return distMap.containsKey(v); }
    public void change(int v, double dist) {
        pq.remove(v);
        distMap.put(v, dist);
        pq.add(v);
    }
    public boolean isEmpty() { return pq.isEmpty(); }
    public int delMin() {
        int v = pq.poll();
        distMap.remove(v);
        return v;
    }
}
// Dijkstra 算法
class DijkstraSP {
    private DirectedEdge[] edgeTo;
    private double[] distTo;
    private IndexMinPQ pq;
    public DijkstraSP(EdgeWeightedDigraph G, int s) {
        edgeTo = new DirectedEdge[G.V()];
        distTo = new double[G.V()];
        Arrays.fill(distTo, Double.POSITIVE_INFINITY);
        distTo[s] = 0.0;
        pq = new IndexMinPQ();
        pq.insert(s, 0.0);

        while (!pq.isEmpty()) {
            relax(G, pq.delMin());
        }
    }
    private void relax(EdgeWeightedDigraph G, int v) {
        for (DirectedEdge e : G.adj(v)) {
            int w = e.to();
            if (distTo[w] > distTo[v] + e.weight()) {
                distTo[w] = distTo[v] + e.weight();
                edgeTo[w] = e;
                if (pq.contains(w)) pq.change(w, distTo[w]);
                else pq.insert(w, distTo[w]);
            }
        }
    }
    public double distTo(int v) { return distTo[v]; }
    public boolean hasPathTo(int v) { return distTo[v] < Double.POSITIVE_INFINITY; }
    public Iterable<DirectedEdge> pathTo(int v) {
        if (!hasPathTo(v)) return null;
        Stack<DirectedEdge> path = new Stack<>();
        for (DirectedEdge e = edgeTo[v]; e != null; e = edgeTo[e.from()])
            path.push(e);
        return path;
    }
}
// 测试用例
public class ShortestPathExample {
    public static void main(String[] args) {
        EdgeWeightedDigraph G = new EdgeWeightedDigraph(8);
        G.addEdge(new DirectedEdge(0, 1, 5.0));
        G.addEdge(new DirectedEdge(0, 2, 0.26));
        G.addEdge(new DirectedEdge(0, 4, 0.38));
        G.addEdge(new DirectedEdge(1, 3, 1.05));
        G.addEdge(new DirectedEdge(2, 7, 0.34));
        G.addEdge(new DirectedEdge(3, 6, 0.52));
        G.addEdge(new DirectedEdge(4, 5, 0.35));
        G.addEdge(new DirectedEdge(5, 1, 0.32));
        G.addEdge(new DirectedEdge(5, 7, 0.28));
        G.addEdge(new DirectedEdge(6, 0, 0.58));
        G.addEdge(new DirectedEdge(6, 2, 0.40));
        G.addEdge(new DirectedEdge(6, 4, 0.93));
        G.addEdge(new DirectedEdge(7, 3, 0.39));
        G.addEdge(new DirectedEdge(7, 5, 0.28));
        int s = 0; // 起点
        DijkstraSP sp = new DijkstraSP(G, s);
        for (int v = 0; v < G.V(); v++) {
            System.out.print(s + " to " + v + " (" + sp.distTo(v) + "): ");
            if (sp.hasPathTo(v)) {
                for (DirectedEdge e : sp.pathTo(v))
                    System.out.print(e + "  ");
            }
            System.out.println();
        }
    }
}
