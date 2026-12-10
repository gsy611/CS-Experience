# 无向图

- 图的基本定义<br>
&emsp;&emsp;• 图（Graph）=一组顶点（Vertex）+一组边（Edge）<br>
&emsp;&emsp;• 无向图：边没有方向<br>
&emsp;&emsp;&emsp;&emsp;◦ v–w 和 w–v 是同一条边<br>

- 无向图的 API:public class Graph<br>
核心操作:<br>

|方法               |             作用              |
|------------------|------------------------------|
|Graph(int V)      |         创建 V 个顶点的空图     |
|Graph(In in)      |         从文件读入图           |   
|int V()           |         顶点数                |
|int E()           |         边数                  |
|void addEdge(v, w)|         加一条 v–w 的边        |
|Iterable<Integer> adj(v) |   v 的所有邻接点

所有图算法只依赖 adj(v),adj(v)表示：顶点 v 的所有“相邻顶点”的集合。也就是说：和 v 有边直接相连的所有顶点。<br>
如果没有adj(v)：<br>
&emsp;&emsp;• DFS / BFS 不知道下一步往哪走<br>
&emsp;&emsp;• 要判断“v 和 w 是否相连”，就只能：<br>
&emsp;&emsp;&emsp;&emsp;◦ 扫描 所有边<br>
&emsp;&emsp;&emsp;&emsp;◦ 或扫描 整个矩阵<br>
&emsp;&emsp;• 结果：又慢又复杂<br>
adj(v) vs “直接存边”的区别<br>

|方法             |        找 v 的邻居          |
|----------------|----------------------------|
|边数组           |       扫所有边              |
|邻接矩阵         |        扫一整行             |
|adj(v)          |        只看真正相邻的        |

adj(v) 只关心“有边的地方”<br>

- 图处理的设计模式<br>
图 ≠ 算法<br>
&emsp;&emsp;• Graph：只负责存结构<br>
&emsp;&emsp;• 每个算法：一个独立的类<br>
&emsp;&emsp;&emsp;&emsp;◦ 构造函数里“预处理”<br>
&emsp;&emsp;&emsp;&emsp;◦ 方法负责回答问题<br>
例如：<br>

```text
Graph G = new Graph(V);//构建图
Search search = new Search(G,s);//在图G上从顶点s开始搜索
boolean visited=search.marked(v);//查询顶点v是否被搜索过
```

<br>

- 深度优先搜索（DFS）<br>
&emsp;&emsp;1.DFS 在干什么？<br>
&emsp;&emsp;&emsp;&emsp;从起点 s 出发：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 标记当前顶点<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 递归访问所有没访问过的邻接点<br>
&emsp;&emsp;&emsp;&emsp;像走迷宫：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 一条路走到底<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 走不通就回退<br>
&emsp;&emsp;2.DFS代码（最重要的算法之一）<br>

```text
private void dfs(Graph G,int v) {
    marked[v]=true;
    for (int w:G.adj(v)){
        if(!marked[w])
            dfs(G,w);
    }
}
```

<br>
&emsp;&emsp;marked[v]=true：就是告诉算法“我已经访问过这个顶点了，以后不要重复访问”<br>
&emsp;&emsp;例子：<br>

```text
0—1
| |
2—3
```

<br>
&emsp;&emsp;初始 marked = [false, false, false, false]<br>
&emsp;&emsp;调用dfs(G,0)：<br>
&emsp;&emsp;marked[0] = true → [true, false, false, false]<br>
&emsp;&emsp;访问邻居 1 → marked[1] = true → [true, true, false, false]<br>
&emsp;&emsp;访问邻居 3 → marked[3] = true → [true, true, false, true]<br>
&emsp;&emsp;访问邻居 2 → marked[2] = true → [true, true, true, true]<br>
&emsp;&emsp;最终所有顶点都被标记一次，递归停止。<br>
&emsp;&emsp;for(int w:G.adj(v))：增强型 for 循环（for-each），在 DFS 里用来遍历顶点 v 的所有邻居<br>
&emsp;&emsp;&emsp;&emsp;语法结构：<br>
&emsp;&emsp;&emsp;&emsp;for(元素类型 元素变量 : 集合或数组) {<br>
&emsp;&emsp;&emsp;&emsp;}<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 元素类型：集合中每个元素的类型，这里是 int（顶点编号）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 元素变量：循环时当前元素，这里是 w<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 集合或数组：要遍历的数据，这里是G.adj(v)（顶点 v 的邻居集合）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 例如图如下：<br>

```text
0 — 1
|   |
2 — 3
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• G.adj(0) → [1, 2]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 循环时 w 会先取 1，然后取 2<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;流程示意：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;假设图如下：<br>

```text
0 — 1
|   |
2 — 3
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;从顶点 0 开始 DFS：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 访问 0 → marked[0] = true<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 遍历邻居：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 邻居 1 → !marked[1] 为 true → dfs(G, 1)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 访问 1 → marked[1] = true<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 遍历邻居：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 邻居 0 → 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 邻居 3 → !marked[3] 为 true → dfs(G, 3)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 访问 3 → marked[3] = true<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 遍历邻居：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 邻居 1 → 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 邻居 2 → !marked[2] 为 true → dfs(G, 2)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 访问 2 → marked[2] = true<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 遍历邻居：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 邻居 0 → 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 邻居 3 → 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;最终，所有可达顶点都被访问一次。<br>

- 用DFS找路径（DepthFirstPaths）<br>
核心思想：edgeTo[]<br>
edgeTo[w] = v;<br>
表示：第一次到达 w，是从 v 走过来的<br>
edgeTo[] 构成了一棵：<br>
&emsp;&emsp;• 以 s 为根的 DFS 树<br>
构造路径的方法:<br>
从 v 反向追溯：v → edgeTo[v] → edgeTo[edgeTo[v]] → ... → s<br>
代码：<br>

```text
for (int x = v; x != s; x = edgeTo[x])
    path.push(x);
path.push(s);
```

<br>
时间复杂度：与路径长度成正比<br>
例子：<br>

```text
0 — 1 — 3
|    
2
```

<br>
要找从 0 到 3 的路径：<br>
回溯步骤<br>
&emsp;&emsp;1. x = 3 → path.push(3) → 栈：[3]<br>
&emsp;&emsp;2. x = edgeTo[3] = 1 → path.push(1) → 栈：[3, 1]<br>
&emsp;&emsp;3. x = edgeTo[1] = 0 → 循环结束<br>
&emsp;&emsp;4. path.push(0) → 栈：[3, 1, 0]<br>
注意：栈是后进先出，所以如果我们弹出栈元素，顺序就是 0 → 1 → 3，即正确的 s → v 路径<br>
这里使用栈（Stack），最主要的原因是我们是从终点 v 开始反向寻找路径，但最终希望按照起点 s 到终点 v 的正向顺序输出路径。栈刚好可以帮助我们反转这个顺序<br>

- 深度优先搜索（DFS）的问题<br>
&emsp;&emsp;• DFS 的路径：<br>
&emsp;&emsp;&emsp;&emsp;◦ 取决于图的表示<br>
&emsp;&emsp;&emsp;&emsp;◦ 取决于递归 / 栈的顺序<br>
&emsp;&emsp;• DFS 的目标是：尽可能往深处走<br>
&emsp;&emsp;• 所以：<br>
&emsp;&emsp;&emsp;&emsp;◦ 先找到的路径不一定最短<br>
&emsp;&emsp;&emsp;&emsp;◦ DFS 没有“距离”的概念<br>
&emsp;&emsp;结论：DFS 和“最短路径”目标无关<br>

- 广度优先搜索（BFS）<br>
BFS 的策略是：按“离起点的距离”一层一层地扩展<br>
也就是说：<br>
&emsp;&emsp;• 先访问：<br>
&emsp;&emsp;&emsp;&emsp;◦ 距离 s 1 条边的顶点<br>
&emsp;&emsp;• 再访问：<br>
&emsp;&emsp;&emsp;&emsp;◦ 距离 s 2 条边的顶点<br>
&emsp;&emsp;• 再访问：<br>
&emsp;&emsp;&emsp;&emsp;◦ 距离 s 3 条边的顶点<br>
&emsp;&emsp;• ……<br>
第一次到达某个顶点时，一定是最短路径<br>

```text
例子：
    0
   / \
  1   2
  |   |
  3   4
```

<br>
&emsp;&emsp;• 初始化<br>

```text
queue = [0]
marked = [true, false, false, false, false]
```

<br>
&emsp;&emsp;• 步骤 1：出队 0 → 遍历邻居 1,2<br>
&emsp;&emsp;&emsp;&emsp;◦ 标记并入队<br>

```text
queue = [1,2]
marked = [true,true,true,false,false]
```

<br>
&emsp;&emsp;• 步骤 2：出队 1，队列变为 queue = [2]→ 遍历邻居 0,3<br>
&emsp;&emsp;&emsp;&emsp;◦ 0 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;◦ 3 未访问 → 标记入队<br>

```text
queue = [2,3]
marked = [true,true,true,true,false]
```

<br>
&emsp;&emsp;• 步骤 3：出队 2 → 遍历邻居 0,4<br>
&emsp;&emsp;&emsp;&emsp;◦ 0 已访问，跳过<br>
&emsp;&emsp;&emsp;&emsp;◦ 4 未访问 → 标记入队<br>

```text
queue = [3,4]
marked = [true,true,true,true,true]
```

<br>
&emsp;&emsp;• 步骤 4：出队 3 → 邻居 1 已访问 → 跳过<br>

```text
queue = [4]
```

<br>
&emsp;&emsp;• 步骤 5：出队 4 → 邻居 2 已访问 → 跳过<br>

```text
queue = [] → 队列空，结束
```

<br>

- 迷宫比喻<br>
&emsp;&emsp;• DFS：<br>
&emsp;&emsp;&emsp;&emsp;像一个人走迷宫<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 一条路走到黑<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 死胡同才回头<br>
&emsp;&emsp;• BFS：<br>
&emsp;&emsp;&emsp;&emsp;像一群人同时探索<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 每遇到岔路就“分裂”<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 谁最先到达某个点，就留下最短绳子<br>
&emsp;&emsp;这正是 BFS 一定能保证最短路径的直觉原因。<br>
&emsp;&emsp;DFS vs BFS 的“本质差别”<br>

|对比点          |        DFS            |         BFS              |
|---------------|-----------------------|--------------------------|
|使用的数据结构   |       栈（递归）        |            队列           |
|规则           |     LIFO（后进先出）    |        FIFO（先进先出）     |
|搜索方向        |         先深后广       |         先广后深           |
|路径特点        |        长、曲折        |        短、直接            |
|是否保证最短路径  |          否          |        是（无权图）         |

- BFS 中三个核心数组 / 变量<br>
&emsp;&emsp;1.marked[v]<br>
&emsp;&emsp;&emsp;&emsp;• v 是否已经访问过<br>
&emsp;&emsp;&emsp;&emsp;• 防止重复、死循环<br>
&emsp;&emsp;2.edgeTo[v]<br>
&emsp;&emsp;&emsp;&emsp;• 到达 v 的前一个顶点<br>
&emsp;&emsp;&emsp;&emsp;• 构成一棵以 s 为根的 最短路径树<br>
&emsp;&emsp;&emsp;&emsp;用它可以反向还原路径：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v → edgeTo[v] → edgeTo[edgeTo[v]] → … → s<br>
&emsp;&emsp;3.Queue<br>
&emsp;&emsp;&emsp;&emsp;• 保证先发现的顶点先被处理<br>
&emsp;&emsp;&emsp;&emsp;• 保证“按距离递增”的顺序搜索<br>

- DFS 的第一个应用：连通分量（CC）<br>
什么是连通分量？<br>
在一个无向图中：<br>
&emsp;&emsp;• 连通分量（Connected Component）是指图中所有顶点集合，满足：<br>
&emsp;&emsp;&emsp;&emsp;1. 这些顶点之间任意两点都有路径相连<br>
&emsp;&emsp;&emsp;&emsp;2. 集合之外的顶点与集合内的顶点没有路径相连<br>

```text
0 — 1    3 — 4
|         
2
```

<br>
顶点 0,1,2 互相连通 → 一个连通分量<br>
顶点 3,4 互相连通 → 另一个连通分量<br>
所以整个图有2个连通分量 “连通”是一个等价关系（满足：自反、对称、传递）<br>
因此可以把所有顶点划分成若干个等价类,每个等价类就是一个连通分量（Connected Component）<br>

- DFS 的其他两个经典应用<br>
1.检测环（Cycle）<br>
思想<br>
&emsp;&emsp;• DFS 时记录“从哪里来”<br>
&emsp;&emsp;• 如果遇到：<br>
&emsp;&emsp;&emsp;&emsp;◦ 已访问过<br>
&emsp;&emsp;&emsp;&emsp;◦ 但不是父节点<br>
&emsp;&emsp;&emsp;&emsp;存在环<br>
else if (w != u)hasCycle = true;<br>

2.二分图 / 双色问题（TwoColor）<br>
思想<br>
&emsp;&emsp;• DFS 染色（true / false）<br>
&emsp;&emsp;• 相邻点颜色必须不同<br>
&emsp;&emsp;• 若发现相邻点同色 → 不是二分图<br>
数学等价：图可二分 ⇔ 图中不存在奇环<br>

# 有向图

- 什么是有向图（Digraph）<br>
核心区别一句话：<br>
&emsp;&emsp;无向图：边是双向的<br>
&emsp;&emsp;有向图：边是单向的（有序对）<br>
&emsp;&emsp;&emsp;&emsp;• 边表示为 v → w<br>
&emsp;&emsp;&emsp;&emsp;• v 是起点（from / tail）<br>
&emsp;&emsp;&emsp;&emsp;• w 是终点（to / head）<br>

重要术语<br>

|名称              |              含义                          |
|------------------|-------------------------------------------|
|出度 outdegree    |      从 v 指出去的边数                       |          
|入度 indegree     |      指向 v 的边数                          |
|有向路径           |      所有边方向一致                          |  
|有向环             |     起点 = 终点的有向路径                    | 
|DAG               |     有向无环图（Directed Acyclic Graph）    |   

有向图中：v 能到 w，不代表 w 能到 v<br>

- 有向环Vs无向环<br>
无向环（Undirected Cycle）:<br>
&emsp;&emsp;定义：<br>
&emsp;&emsp;&emsp;&emsp;在无向图中，存在一条路径：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 从某个顶点出发<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 不重复边<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 最后回到该顶点<br>

```text
A — B
|   |
D — C
```

<br>
A–B–C–D–A 是一个无向环<br>

&emsp;&emsp;特点:<br>
&emsp;&emsp;&emsp;&emsp;• 只要“能绕一圈”<br>
&emsp;&emsp;&emsp;&emsp;• 不考虑方向（因为没方向）<br>

有向环（Directed Cycle）:<br>
&emsp;&emsp;定义:<br>
&emsp;&emsp;&emsp;&emsp;在有向图中，存在一条路径：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 完全沿着箭头方向<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 从某个顶点出发<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 回到自己<br>

```text
A → B → C
↑       ↓
└───---─┘
```

<br>
A → B → C → A 是有向环<br>

&emsp;&emsp;特点:<br>
&emsp;&emsp;&emsp;&emsp;• 方向非常关键<br>
&emsp;&emsp;&emsp;&emsp;• 反着走不算<br>

- 有向环 & DAG(有向无环)<br>
为什么环很重要？<br>
&emsp;&emsp;• 有环 → 任务无法安排<br>
&emsp;&emsp;• 无环 → 可以拓扑排序<br>


- 有向图中的“可达性”：<br>
可达性（Reachability）：从某个（或某些）起点出发，顺着有向边，能到达哪些顶点？<br>
关键点：只能沿着箭头方向走

单点可达性:从 s 出发，能到哪些点？<br>
用DFS，和无向图代码几乎一样,只是方向必须顺着边走,DirectedDFS(G, s)<br>

多点可达性:从一组起点 sources，能到哪些点？<br>
用于：<br>
&emsp;&emsp;• 垃圾回收（GC）<br>
&emsp;&emsp;• 权限 / 依赖分析<br>

实际应用：垃圾回收（Mark–Sweep）<br>
&emsp;&emsp;• 顶点 = 对象<br>
&emsp;&emsp;• 边 = 引用<br>
&emsp;&emsp;• 从根对象出发，引用DFS<br>
&emsp;&emsp;• 没被标记的 → 回收<br>

GC 两个阶段<br>
&emsp;&emsp;1.Mark（标记）<br>
&emsp;&emsp;&emsp;&emsp;• 从根对象集合出发<br>
&emsp;&emsp;&emsp;&emsp;• 沿着“引用关系” DFS / BFS<br>
&emsp;&emsp;&emsp;&emsp;• 标记所有 可达对象<br>
&emsp;&emsp;这一步 = 多点可达性<br>
&emsp;&emsp;2.Sweep（清除）<br>
&emsp;&emsp;&emsp;&emsp;• 扫描所有对象<br>
&emsp;&emsp;&emsp;&emsp;• 没被标记的对象 → 回收<br>

- 拓扑排序（Topological Sort）<br>
给一个 DAG（有向无环图） 的所有顶点排一个线性顺序，使得对每一条有向边 u → v，u 一定排在 v 前面。<br>
当且仅当图是 DAG，才能拓扑排序<br>
拓扑排序 = DFS 的逆后序（reverse postorder）<br>
实现流程：<br>
&emsp;&emsp;1. 先检测是否有环<br>
&emsp;&emsp;2. 对 DAG 做 DFS<br>
&emsp;&emsp;3. 输出 reversePost<br>

应用场景<br>

|场景            |            含义          |
|---------------|--------------------------|
|课程安排         |           先修课         |
|任务调度         |           依赖关系       | 
|Java 继承       |           extends       |
|编译依赖         |           模块顺序       |

- 强连通性（Directed Graph 的“连通”）<br>
定义:强连通分量是有向图的“连通分量”版本<br>
有向图：<br>
A → B → C → A<br>
D → E<br>
F<br>
分析：<br>
&emsp;&emsp;1. {A, B, C}<br>
&emsp;&emsp;&emsp;&emsp;◦ A → B → C → A<br>
&emsp;&emsp;&emsp;&emsp;◦ B → C → A → B<br>
&emsp;&emsp;&emsp;&emsp;◦ C → A → B → C<br>
&emsp;&emsp;互相可达 → 一个 SCC<br>
&emsp;&emsp;2. {D, E}<br>
&emsp;&emsp;&emsp;&emsp;◦ D → E<br>
&emsp;&emsp;&emsp;&emsp;◦ E 不能到 D<br>
&emsp;&emsp;互相不可达 → 不是 SCC<br>
&emsp;&emsp;&emsp;&emsp;◦ 所以 D 和 E 各自是单独的 SCC<br>
&emsp;&emsp;3. {F}<br>
&emsp;&emsp;&emsp;&emsp;◦ 单顶点，没有出边 → 单顶点 SCC<br>
&emsp;&emsp;最终 SCC 集合：<br>
&emsp;&emsp;&emsp;&emsp;{A,B,C}, {D}, {E}, {F}<br>
对比:<br>

|概念         |       连通分量 (Connected Component)    |      强连通分量 (Strongly Connected Component, SCC) |
|------------|----------------------------------------|---------------------------------------------------|
|图类型       |       无向图                            |      有向图                                        |
|定义         |      顶点集合内任意两个顶点 存在路径互通    |      顶点集合内任意两个顶点 u, v，u→v 且 v→u           |
|是否考虑方向  |       不考虑                            |      必须顺着边的方向                                |
|最大性       |       是最大连通顶点集合                  |      是最大强连通顶点集合                             |   
|每个顶点归属  |       只属于一个连通分量                  |      只属于一个 SCC                                 |
