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

所有图算法只依赖 adj(v),adj(v)表示：顶点 v 的所有“相邻顶点”的集合。也就是说和 v 有边直接相连的所有顶点。<br>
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

# Minimum spanning tress
- 1.什么是生成树 & 最小生成树<br>
&emsp;&emsp;生成树（Spanning Tree）<br>
&emsp;&emsp;&emsp;&emsp;• 包含所有顶点,恰好有 V−1条边<br>
&emsp;&emsp;&emsp;&emsp;• 无环：不能形成 Cycle（环）<br>
&emsp;&emsp;&emsp;&emsp;• 连通（Connected）：任意两个顶点之间都能通过路径到达<br>
&emsp;&emsp;最小生成树（MST）<br>
&emsp;&emsp;&emsp;&emsp;• 所有生成树中边权和最小的那一棵<br>
&emsp;&emsp;&emsp;&emsp;• 如果边权都不相同 ⇒ MST 唯一<br>

```text
假设有图：
    2
 A------B
 | \    |
6| 3 \  |1
 |     \|
 C------D
    5

顶点：A, B, C, D
边权分别标在边上
```

<br>
Step 1：找生成树<br>
&emsp;&emsp;生成树要求：<br>
&emsp;&emsp;&emsp;&emsp;• 必须连通<br>
&emsp;&emsp;&emsp;&emsp;• 无环<br>
&emsp;&emsp;&emsp;&emsp;• 包含所有顶点：A、B、C、D,一个都不能少,边数 = 4-1 = 3 条<br>
&emsp;&emsp;可能的生成树：<br>
&emsp;&emsp;&emsp;&emsp;1. MST1: {A-B, B-D, A-C} → 边权和 = 2 + 1 + 6 = 9<br>
&emsp;&emsp;&emsp;&emsp;2. MST2: {A-B, B-D, C-D} → 边权和 = 2 + 1 + 5 = 8<br>
&emsp;&emsp;&emsp;&emsp;3. MST3: {A-B, A-C, C-D} → 边权和 = 2 + 6 + 5 = 13<br>
Step 2：找最小生成树<br>
&emsp;&emsp;• 比较边权和<br>
&emsp;&emsp;• 最小的是 MST2<br>
&emsp;&emsp;&emsp;&emsp;◦ 边集合 = {A-B (2), B-D (1), C-D (5)}<br>
&emsp;&emsp;&emsp;&emsp;◦ 权重和 = 8<br>
&emsp;&emsp;这就是 最小生成树<br>

- 2.切分定理<br>
切分（Cut）:把所有顶点分成两个非空、不重叠的集合。<br>
横切边:一端在第一个集合，另一端在第二个集合的边<br>
切分定理:在任意一个切分中，权重最小的横切边，一定属于最小生成树。<br>
证明思路:<br>
&emsp;&emsp;• 假设最小横切边不在MST<br>
&emsp;&emsp;• 把它加进去 ⇒ 出现一个环<br>
&emsp;&emsp;• 环中一定还有一条更重的横切边<br>
&emsp;&emsp;• 删掉那条更重的边 ⇒ 得到更小权重的生成树,与“最小”矛盾,所以这条边必须在MST中<br>

```text
假设图：
    2
 A—— —— B
 |      |
6|      |1
 |      |
 C—— —— D
    5
```

<br>
• Step 1：切分<br>
&emsp;&emsp;◦ 已选顶点：{A}<br>
&emsp;&emsp;◦ 未选顶点：{B,C,D}<br>
&emsp;&emsp;&emsp;&emsp;• 横切边：A-B(2), A-C(6)<br>
&emsp;&emsp;&emsp;&emsp;• 最小横切边：A-B(2) → 加入 MST<br>
• Step 2：更新切分<br>
&emsp;&emsp;◦ 已选顶点：{A,B}<br>
&emsp;&emsp;◦ 未选顶点：{C,D}<br>
&emsp;&emsp;&emsp;&emsp;• 横切边：B-D(1), A-C(6) → 最小边 B-D(1) → 加入 MST<br>
&emsp;&emsp;&emsp;&emsp;• 重复直到 MST 完成<br>

- 3.贪心思想<br>
思想：每一步都选择当前看来最好的选择，希望通过一系列局部最优选择，得到全局最优结果。<br>
MST可以用贪心算法解决：在 MST 中，我们每一步都尽可能选择权重小的、符合条件的边<br>
注意：贪心不是不管条件地选最小的边。<br>
&emsp;&emsp;例如 A-D(3) 虽然权重较小，但如果已经选择了 A-B(2) 和 B-D(1)，再选择 A-D(3) 就会形成环。<br>
&emsp;&emsp;因此，选择边必须满足 MST 的要求。<br>
&emsp;&emsp;通用套路：<br>
&emsp;&emsp;&emsp;&emsp;1. 找一个切分<br>
&emsp;&emsp;&emsp;&emsp;2. 选该切分中最小的横切边<br>
&emsp;&emsp;&emsp;&emsp;3. 加入 MST<br>
&emsp;&emsp;&emsp;&emsp;4. 重复直到有 V−1条边<br>
&emsp;&emsp;&emsp;&emsp;Prim和Kruskal本质上都在做这件事<br>

- 4.两大经典算法<br>
&emsp;&emsp;1.Prim 算法（“长一棵树”）：一开始只有一棵包含一个顶点的小树，然后不断向外扩展，最终长成一棵包含所有顶点的树<br>
&emsp;&emsp;&emsp;&emsp;操作流程<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 选择起点顶点加入MST<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 找横切边（连接 MST 与未加入顶点的边）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3. 选择最小边加入MST → 将新的顶点加入S<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4. 重复步骤2-3，直到MST有V−1 条边<br>
&emsp;&emsp;&emsp;&emsp;Prim 的 Lazy 和 Eager 两个版本<br>

|版本                   |                     特点                      |
|----------------------|-----------------------------------------------|
|Lazy Prim             |          把横切边放进优先队列，取出时检查是否已经失效|
|Eager Prim            |          用索引优先队列，更快、更省空间            |

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;简单理解：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Lazy Prim： 队列里可能有一些已经不需要的边。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Eager Prim： 及时更新每个顶点的最优连接边，避免保存太多无用边。<br>
&emsp;&emsp;&emsp;&emsp;时间复杂度:<br>

|实现	                    |        时间复杂度         |
|--------------------------|--------------------------|
|Lazy Prim（二叉堆）	     |        O(E log E)        |
|Eager Prim（二叉堆）	     |        O(E log V)        |

&emsp;&emsp;&emsp;&emsp;适合稠密图<br>

例子：

```text
图：
     2
 A ------ B
 | \      |
6|  3\    | 1
 |      \ |
 C ------ D
     5
```

<br>
&emsp;&emsp;&emsp;&emsp;Step 1：从 A 出发<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 已加入MST顶点集合:S = {A},未加入：V-S={B,C,D}<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 横切边（连接 S 与 V-S）= A-B(2), A-C(6),A-D(3)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 选最小边 A-B(2) → MST = {A-B}<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 新加入顶点 B → S = {A,B}<br>
&emsp;&emsp;&emsp;&emsp;Step 2：更新横切边<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 横切边 = A-C(6), B-D(1),A-D(3)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 选最小边 B-D(1) → MST = {A-B, B-D}<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 新加入顶点 D → S = {A,B,D}<br>
&emsp;&emsp;&emsp;&emsp;Step 3：更新横切边<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 横切边 = A-C(6), D-C(5)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 选最小边 D-C(5) → MST = {A-B, B-D, D-C}<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• MST完成（V−1=3 条边）<br>
&emsp;&emsp;&emsp;&emsp;MST 边集合 = {A-B, B-D, D-C}<br>
&emsp;&emsp;&emsp;&emsp;权重和 = 2 + 1 + 5 = 8<br>


&emsp;&emsp;2.Kruskal 算法（“连森林”）：一开始每个顶点都是一棵独立的小树，然后不断选择最小边，把不同的树连接起来<br>
&emsp;&emsp;&emsp;&emsp;思想<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 按边权从小到大排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 能加就加（不形成环）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 用 Union-Find 来判断两个顶点是否已经属于同一个连通分量，也就是是否成环<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;它有两个核心操作：Find(x)：查找x属于哪个集合；Union(x,y)：合并x和y所在的集合<br>
&emsp;&emsp;&emsp;&emsp;过程<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 开始是V棵单点树<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 每加一条边就合并两棵树<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 最后只剩一棵<br>
&emsp;&emsp;&emsp;&emsp;复杂度<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 时间：ElogE<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 空间：E<br>
&emsp;&emsp;&emsp;&emsp;适合稀疏图<br>

例子：

```text
图：
     2
 A ------ B
 | \      |
6|  3\    | 1
 |      \ |
 C ------ D
     5

开始：4 棵独立的小树
A           B           C           D
四个独立连通分量
```

<br>
&emsp;&emsp;&emsp;&emsp;将所有边按权重从小到大排序：B-D(1), A-B(2), D-C(5), A-C(6)<br>
&emsp;&emsp;&emsp;&emsp;Step 1：边 B-D(1)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• B 和 D 不在同一个连通分量 → 加入 MST<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• MST = {B-D}<br>
&emsp;&emsp;&emsp;&emsp;Step 2：边 A-B(2)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• A 和 B 不在同一个分量 → 加入 MST<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• MST = {B-D, A-B}<br>
&emsp;&emsp;&emsp;&emsp;Step 3：边 D-C(5)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• D 和 C 不在同一个分量 → 加入 MST<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• MST = {B-D, A-B, D-C}<br>
&emsp;&emsp;&emsp;&emsp;Step 4：边 A-C(6)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• A 和 C 已经在同一个连通分量 → 会形成环 → 忽略<br>
&emsp;&emsp;&emsp;&emsp;MST 边集合 = {B-D, A-B, D-C}<br>
&emsp;&emsp;&emsp;&emsp;权重和 = 8<br>

- 5.Prim vs Kruskal <br>

|对比            |            Prim             |             Kruskal        |
|---------------|------------------------------|----------------------------|
|思想            |           扩展一棵树          |             合并多棵树       |
|起点            |           一个顶点            |             所有边          |
|核心结构         |           优先队列            |            排序 + 并查集    |
|更适合          |            稠密图             |             稀疏图          |

- 6.API 和数据结构<br>
Edge：<br>
&emsp;&emsp;• 保存：两个顶点 + 权重<br>
&emsp;&emsp;• 实现 Comparable ⇒ 按权重比较<br>

```text
public class Edge implements Comparable<Edge> {

    private final int v;
    private final int w;
    private final double weight;

    public Edge(int v, int w, double weight) {
        this.v = v;
        this.w = w;
        this.weight = weight;
    }

    public double weight() {
        return weight;
    }

    public int either() {
        return v;
    }

    public int other(int vertex) {
        if (vertex == v) return w;
        if (vertex == w) return v;
        throw new IllegalArgumentException();
    }

    @Override
    public int compareTo(Edge that) {
        return Double.compare(this.weight, that.weight);
    }
}
```

<br>
EdgeWeightedGraph：<br>
&emsp;&emsp;• 邻接表存 Edge<br>
&emsp;&emsp;&emsp;&emsp;邻接表的意思是：每个顶点都维护一个列表，记录与它直接相连的边。<br>
例如：<br>

|顶点	            |           邻接表（连接的边）                      |
|------------------|-------------------------------------------------|
|A	               |            AB(2), AC(6), AD(3)                 |
|B	               |            AB(2), BD(1)                        |
|C	               |            AC(6), CD(5)                        |
|D	               |            AD(3), BD(1), CD(5)                 |

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;注意：这里存储的是Edge对象，而不仅仅是相邻顶点,因为 MST 算法不仅需要知道顶点之间是否连接，还需要知道边的权重。<br>
&emsp;&emsp;• 一条边对象，但在两个顶点表中各有引用<br>
MST API:<br>

```text
Iterable<Edge> edges(); // MST 的所有边
double weight();        // 总权重,这里使用 double，是因为边权不一定是整数
```

<br>
&emsp;&emsp;这里的 API 可以理解为：MST 类向外提供的两个方法，让其他代码能够获取最小生成树的信息<br>

- 把三个部分联系起来,这是整个 API 和数据结构的关系：<br>

```text
EdgeWeightedGraph
使用邻接表存储整个带权图
        ↓
Edge
保存两个顶点和权重，支持按权重比较
        ↓
Prim / Kruskal
使用图中的边，计算最小生成树
        ↓
MST API
edges()：返回 MST 的边
weight()：返回 MST 的总权重
```

# 最短路径

- 1.最短路径问题基本定义<br>
&emsp;&emsp;• 路径是有向的：必须考虑边的方向。<br>
&emsp;&emsp;• 权重可以表示多种量：不仅是距离，还可能是时间、费用等。<br>
&emsp;&emsp;• 可达性问题：若顶点不可达，则不存在路径。<br>
&emsp;&emsp;• 负权重情况：增加复杂性（Dijkstra 算法不支持负权重）。<br>
&emsp;&emsp;• 简单路径：最短路径一般不含环。<br>
&emsp;&emsp;• 路径可能不唯一：找到一条最短路径即可。<br>
&emsp;&emsp;• 平行边、自环：选择权重最小的平行边，自环一般忽略。<br>

- 2.最短路径树 (Shortest Path Tree, SPT)<br>
&emsp;&emsp;• 单点最短路径问题：给定起点s，计算到所有可达顶点的最短路径。<br>
&emsp;&emsp;• SPT是由 s 到所有可达顶点的最短路径组成的有向树。<br>
&emsp;&emsp;• 表示方法：使用 edgeTo[] 数组存储父链接，每个 edgeTo[v] 为到达 v 的最后一条边。<br>
&emsp;&emsp;• distTo[] 数组存储从起点 s 到每个顶点 v 的最短距离。<br>

- 3.加权有向图的数据结构<br>
&emsp;&emsp;• 边 (DirectedEdge) 类：<br>

```text
class DirectedEdge {
int from(), to();
double weight();
}
```

<br>
&emsp;&emsp;• 图 (EdgeWeightedDigraph) 类：<br>
&emsp;&emsp;&emsp;&emsp;◦ 邻接表存储每个顶点的出边列表。<br>
&emsp;&emsp;&emsp;&emsp;◦ 方法：addEdge(), adj(v), edges(), V(), E()<br>
&emsp;&emsp;• 每条边只在起点顶点的邻接表中出现一次，支持自环和平行边。<br>

- 4.松弛操作 (Relaxation)：检查有没有更短的路线，并在发现更短路线时更新记录<br>
&emsp;&emsp;• 边的松弛：检查一条边是否可以改善到达终点的最短路径：<br>

```text
if(distTo[w] > distTo[v] + e.weight()) {//判断：经过 v 到达 w，会不会比目前记录的距离更短
distTo[w] = distTo[v] + e.weight();//如果更短，就更新从起点到 w 的距离
edgeTo[w] = e;//记录最后经过的边
}
//为什么需要 edgeTo[]？
//因为仅仅知道最短距离是多少还不够，我们还需要知道具体经过哪些边
```

<br>
&emsp;&emsp;• 顶点的松弛：把当前顶点的所有出边都拿出来，逐条执行边的松弛操作<br>
&emsp;&emsp;• 松弛是最短路径算法的核心操作，是局部操作保证全局最优的基础。<br>

- 5.最短路径算法理论基础<br>
&emsp;&emsp;• 最优性条件：distTo[w] 是最短路径的长度，当且仅当所有边 v->w 满足 distTo[w] <= distTo[v] + weight。<br>
&emsp;&emsp;• 通用算法：<br>
&emsp;&emsp;&emsp;&emsp;1. 初始化 distTo[s] = 0，其他为 ∞。<br>
&emsp;&emsp;&emsp;&emsp;2. 反复放松所有边，直到没有有效边。<br>
&emsp;&emsp;&emsp;&emsp;3. distTo[v] 即为最短路径长度，edgeTo[v] 为路径最后一条边。<br>

- 6.Dijkstra 算法<br>
&emsp;&emsp;• 适用条件：非负权重的加权有向图。<br>
&emsp;&emsp;• 思路：<br>
&emsp;&emsp;&emsp;&emsp;1. 用优先队列每次优先取出当前距离起点最近、还没有确定最短距离的顶点。<br>
&emsp;&emsp;&emsp;&emsp;2. 松弛该顶点的所有出边。<br>
&emsp;&emsp;&emsp;&emsp;3. 将该顶点加入最短路径树。<br>
&emsp;&emsp;• 数据结构：<br>
&emsp;&emsp;&emsp;&emsp;◦ distTo[]：起点到每个顶点的最短距离<br>
&emsp;&emsp;&emsp;&emsp;◦ edgeTo[]：到达顶点的最后一条边<br>
&emsp;&emsp;&emsp;&emsp;◦ IndexMinPQ：优先队列管理待放松的顶点<br>
&emsp;&emsp;• 时间复杂度：O(E log V)，空间复杂度：O(V + E)。<br>

- 7.API设计<br>
&emsp;&emsp;• 构造函数：计算最短路径树<br>
&emsp;&emsp;• 查询方法：<br>
&emsp;&emsp;&emsp;&emsp;◦ distTo(v)：返回起点到 v 的最短距离<br>
&emsp;&emsp;&emsp;&emsp;◦ hasPathTo(v)：是否存在路径<br>
&emsp;&emsp;&emsp;&emsp;◦ pathTo(v)：返回从起点到 v 的最短路径边序列<br>

- 总结核心逻辑<br>
&emsp;&emsp;1. 最短路径算法依赖松弛操作。<br>
&emsp;&emsp;2. 使用 edgeTo[] + distTo[] 表示最短路径树。<br>
&emsp;&emsp;3. Dijkstra算法利用优先队列，每次选取最短距离顶点放松。<br>
&emsp;&emsp;4. 可以查询任意起点到可达顶点的最短路径和距离。<br>