import java.util.*;

class Edge implements Comparable<Edge> {
    int u, v, weight;
    Edge(int u, int v, int weight) {
        this.u = u;
        this.v = v;
        this.weight = weight;
    }

    @Override
    public int compareTo(Edge other) {//比较当前边和另一条边的权重
        return this.weight - other.weight;
    }
}

class UnionFind {//判断如果加入一条边，是否会形成 Cycle
    int[] parent;
    UnionFind(int n) {
        parent = new int[n];
        for (int i = 0; i < n; i++)//初始化：每个顶点属于自己的集合
            parent[i] = i;
    }

    int find(int x) {//这种优化叫做 Path Compression（路径压缩）。
        if (parent[x] != x)
            parent[x] = find(parent[x]);
        return parent[x];
    }

//尝试把顶点 a 和顶点 b 所属的两个集合合并，如果它们已经属于同一个集合就不能合并，因为这意味着加入这条边会形成环。
    boolean union(int a, int b) {
        int pa = find(a);
        int pb = find(b);
        if (pa == pb) return false;
        parent[pb] = pa;
        return true;
    }
}

public class KruskalMST {
    static final int V = 5;
    public static void kruskal(List<Edge> edges) {
        Collections.sort(edges); // 按权重排序
        UnionFind uf = new UnionFind(V);//初始化并查集
        int totalWeight = 0;
        System.out.println("Kruskal MST edges:");
        for (Edge e : edges) {//使用增强 for 循环，依次遍历排序后的所有边。
            if (uf.union(e.u, e.v)) {
                totalWeight += e.weight;
                System.out.println(e.u + " - " + e.v + " : " + e.weight);
            }
        }
        System.out.println("Total weight = " + totalWeight);
    }

    public static void main(String[] args) {
        List<Edge> edges = new ArrayList<>();//创建一个 ArrayList，用来存储图中的所有边。
        edges.add(new Edge(0, 1, 1));
        edges.add(new Edge(0, 2, 4));
        edges.add(new Edge(0, 3, 3));
        edges.add(new Edge(1, 3, 2));
        edges.add(new Edge(2, 3, 5));
        edges.add(new Edge(3, 4, 7));
        kruskal(edges);
    }
}
 
