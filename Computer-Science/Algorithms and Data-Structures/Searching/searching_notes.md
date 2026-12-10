# Searching

## Symbol Table（符号表）
是一种数据结构，用于存储 Key-Value Pairs<br>
- 每个数据由两部分组成：<br>
Key：键，用于识别和查找数据。<br>
Value：值，与 Key 对应的数据。<br>
- 在符号表中，判断一个键是否存在，首先要定义对象的等价性, 就是判断“这个键和已有键是否相等”=判断“你要找的 key”和“已有 key”是不是同一个,在 Java 中，标准做法是使用equals()方法判断两个对象是否“逻辑上相等”:<br>

```text
String a=new String("abc");
String b=new String("abc");
System.out.println(a==b);//false，==比较引用地址
System.out.println(a.equals(b));//true，equals比较内容
```

- Java中每个对象都继承了equals()方法：<br>
&emsp;&emsp;• 标准类型：如 Integer、Double、String 已实现 equals()<br>
&emsp;&emsp;• 自定义类型：必须重写equals() 方法。<br>
- 核心操作:<br>
(1) 最大键和最小键<br>
&emsp;&emsp;• min()/max()：查询最小/最大键。<br>
&emsp;&emsp;• deleteMin()/deleteMax()：删除最小/最大键及对应值。<br>
&emsp;&emsp;• 类似 优先队列（Priority Queue）的操作，但符号表 不允许重复键。<br>
(2) 向下取整和向上取整<br>
&emsp;&emsp;• floor(key)：小于等于key的最大键。<br>
&emsp;&emsp;• ceiling(key)：大于等于key的最小键。<br>
(3) 排名和选择<br>
&emsp;&emsp;• rank(key)：小于key的键的数量。<br>
&emsp;&emsp;• select(k)：排名为k的键。<br>
(4)范围查找（Range Search）<br>
&emsp;&emsp;查询两个键之间的所有键或数量。<br>
&emsp;&emsp;方法：<br>
&emsp;&emsp;&emsp;&emsp;size(lo, hi)：范围内键的数量<br>
&emsp;&emsp;&emsp;&emsp;keys(lo, hi)：范围内的所有键<br>
&emsp;&emsp;在数据库或大型数据应用中非常实用<br>
&emsp;&emsp;rank(key) :返回小于 key 的键的数量,用来判断 key 在有序符号表中的“位置”或排名。例如如果有序表 [A,B,C,D]，rank(C)=2，因为有两个键<C（A、B）<br>
&emsp;&emsp;select(k) :返回排名为 k 的键,根据“排名”找键。例如select(2)=C（假设从0开始计数）。<br>
- 符号表在处理大型文本（如单词频率统计）时的性能问题:<br>
两个关键因素影响性能<br>
&emsp;&emsp;1. 总单词数（N）<br>
&emsp;&emsp;&emsp;&emsp;◦ 每个单词都需要进行一次查找 (get())。<br>
&emsp;&emsp;&emsp;&emsp;◦ 所以处理时间和输入文本的单词总量直接相关。<br>
&emsp;&emsp;2. 不同单词数/键的数量（M）<br>
&emsp;&emsp;&emsp;&emsp;◦ 每个不同单词都需要插入符号表 (put())。<br>
&emsp;&emsp;&emsp;&emsp;◦ 符号表的大小最终为不同单词数。<br>
&emsp;&emsp;&emsp;&emsp;◦ 查找性能也依赖符号表当前的大小。<br>
也就是说，总时间复杂度大致取决于两部分：处理总单词数 * 查找复杂度+插入不同单词数 * 插入复杂度。<br>
- 基于无序链表实现符号表:<br>
&emsp;&emsp;1.链表实现符号表的基本原理<br>
&emsp;&emsp;&emsp;&emsp;• 使用链表节点（Node）存储键值对(Key,Value)。<br>
&emsp;&emsp;&emsp;&emsp;• Node类：<br>

```text
private class Node {
Key key;
Value val;
Node next;
public Node(Key key, Value val, Node next) {
this.key = key;
this.val = val;
this.next = next;
}
}
```

<br>

&emsp;&emsp;• get(key)：<br>
&emsp;&emsp;&emsp;&emsp;◦ 从链表头开始顺序遍历每个节点。<br>
&emsp;&emsp;&emsp;&emsp;◦ 如果 key.equals(x.key) 成功 → 返回值。<br>
&emsp;&emsp;&emsp;&emsp;◦ 如果遍历结束未找到 → 返回 null。<br>
&emsp;&emsp;• put(key, val)：<br>
&emsp;&emsp;&emsp;&emsp;◦ 遍历链表查找键：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;找到 → 更新值<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;未找到 → 创建新节点插入链表头<br>

```text
public Value get(Key key) {
for (Node x=first;x!=null;x =x.next)
if (key.equals(x.key)) return x.val;
return null;
}

public void put(Key key, Value val) {
for (Node x = first; x != null; x = x.next)
if (key.equals(x.key)) { x.val = val; return; }
first = new Node(key, val, first);
}
```

<br>

&emsp;&emsp;• 顺序查找（Sequential Search）：<br>
&emsp;&emsp;&emsp;&emsp;◦ 从头到尾遍历链表，依次比较每个节点的键。<br>
&emsp;&emsp;&emsp;&emsp;◦ 适合小规模符号表，代码实现简单。<br>
&emsp;&emsp;&emsp;&emsp;2.性能分析<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 未命中查找 / 插入：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 查找一个不存在的键，需要访问链表中 N 个节点。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 插入新键前，需要检查是否已存在 → 也需 N 次比较。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 插入 N 个不同键 → 总比较次数约为 N²/2。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 命中查找：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 查找已经存在的键：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 最坏情况需要 N 次比较。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 平均情况（随机命中）：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 平均比较次数 ≈ N/2。<br>

- get and put:<br>
&emsp;&emsp;1.get(key)——查找操作<br>
&emsp;&emsp;&emsp;&emsp;作用：根据给定的键key查询符号表中对应的值value。<br>
&emsp;&emsp;&emsp;&emsp;输入：一个键 key<br>
&emsp;&emsp;&emsp;&emsp;输出：对应的值value（如果存在）或者null（如果键不存在）<br>
&emsp;&emsp;&emsp;&emsp;过程：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1.遍历符号表中的键（顺序查找或其他结构）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 对比每个键是否等于key（使用equals()或compareTo()）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;意思是：遍历符号表中所有“键”（entries的key部分），看它是不是等于调用get(key)或put(key,value)时传入的那个key<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3. 找到→返回对应值<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4. 找不到→返回null<br>
&emsp;&emsp;&emsp;&emsp;特点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 不会修改符号表<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 是只读操作<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 复杂度取决于符号表实现：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 链表：O(N)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 有序数组（二分查找）：O(log N)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 哈希表：平均 O(1)<br>
示意：<br>

```text
Value val=st.get("apple");
if(val!=null) 
System.out.println("apple出现次数："+val);
```

<br>

&emsp;&emsp;&emsp;&emsp;2.put(key,value)——插入/更新操作<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;作用：在符号表中插入一个新的键值对(key,value)，或者更新已存在键对应的值。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;输入：一个键key和对应值 value<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;输出：通常无返回值（更新符号表）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;过程：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 查找符号表中是否已有key<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 如果存在→更新对应的值为value<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3. 如果不存在→创建一个新的键值对插入符号表<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;特点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 会修改符号表<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 如果键已存在，则覆盖原来的值<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 复杂度取决于符号表实现：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 链表：最坏 O(N)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 有序数组（插入需要移动元素）：O(N)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 哈希表：平均 O(1)<br>
示意：<br>

```text
st.put("apple",1);// 插入
st.put("apple",2);// 更新
```

<br>

- API:<br>
&emsp;&emsp;1.符号表（ST）的基本API<br>
&emsp;&emsp;&emsp;&emsp;符号表是一种键值对存储结构，可以存储key→value：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• put(Key key,Value val)：将键key与值val关联起来。如果键已经存在，会覆盖原来的值。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• get(Key key)：返回键key对应的值，如果不存在则返回null。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• contains(Key key)：判断符号表中是否包含键key，就是判断这个 key 在符号表里“有没有”<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• delete(Key key)：从符号表中删除键key。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• isEmpty()：判断符号表是否为空。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• size()：返回符号表中键值对的数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• keys()：返回符号表中所有键的集合（一般是可迭代的）。<br>
&emsp;&emsp;&emsp;&emsp;这些方法构成了操作符号表的“接口”，也就是API。<br>
&emsp;&emsp;2.集合（SET）的基本API<br>
&emsp;&emsp;&emsp;&emsp;集合是一种只关心键的存在性，不关心值的数据结构：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• add(Key key)：将键加入集合。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• delete(Key key)：从集合中删除键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• contains(Key key)：判断集合中是否包含某个键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• isEmpty()：集合是否为空。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• size()：集合中键的数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• toString()：返回集合的字符串表示（调试用）。<br>
&emsp;&emsp;&emsp;&emsp;SET类可以基于符号表实现，忽略值或者使用占位对象作为值。<br>
&emsp;&emsp;3.有序符号表的扩展API（Red-Black BST支持）<br>
&emsp;&emsp;&emsp;&emsp;如果符号表使用红黑树实现，还可以提供以下操作：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• min()：最小键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• max()：最大键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• floor(Key key)：小于等于key的最大键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• ceiling(Key key)：大于等于key的最小键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• deleteMin()/deleteMax()：删除最小/最大键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• rank(Key key)：返回小于key的键的数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• select(int k)：返回排名为k的键。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• size(Key lo, Key hi)：返回在区间[lo, hi]之间的键的数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• keys(Key lo, Key hi)：返回区间[lo, hi]内的键集合。<br>
&emsp;&emsp;&emsp;&emsp;这些都是有序符号表提供的高级查询功能<br>

## Binary search Symbol Table
BinarySearchST：使用有序数组存储，通过二分查找寻找key,二分查找（Binary Search）非常快，但它只能在“静态、有序”的数组上使用,如果符号表需要频繁插入，就必须用更高级的结构，例如二叉查找树、红黑树或散列表,但如果你的数据不需要插入，只需要查找,例如：身份证数据库、课本给的例子、词典,那么有序数组+二分查找=最快方案

## Sequential Search Symbol Table
SequentialSearchST：使用 Linked List（链表）存储，通过从头到尾逐个查找key<br>
- 它的工作方式是：<br>
&emsp;&emsp;1. 从第一个元素开始<br>
&emsp;&emsp;2. 比较当前元素的 Key 和目标 Key<br>
&emsp;&emsp;3. 如果相同，找到目标<br>
&emsp;&emsp;4. 如果不同，继续检查下一个元素<br>
&emsp;&emsp;5. 如果到达末尾仍然没找到，说明 Key 不存在<br>

## 二叉查找树(BST)

- 1.什么是二叉查找树BST？<br>
&emsp;&emsp;BST是一种数据结构，用来实现有序符号表（Ordered Symbol Table）<br>
&emsp;&emsp;每个结点node 包含：<br>
&emsp;&emsp;&emsp;&emsp;• key（键）<br>
&emsp;&emsp;&emsp;&emsp;• val（值）<br>
&emsp;&emsp;&emsp;&emsp;• left（左子树）<br>
&emsp;&emsp;&emsp;&emsp;• right（右子树）<br>
&emsp;&emsp;&emsp;&emsp;• N（以该结点为根的整棵子树的结点数）<br>
&emsp;&emsp;BST的关键规则：左子树所有键<当前结点键<右子树所有键<br>

- 2.BST的查找get(key) 怎么做？<br>
&emsp;&emsp;例如查找key=K：<br>
&emsp;&emsp;&emsp;&emsp;1. 如果当前结点是null → 没找到（未命中）<br>
&emsp;&emsp;&emsp;&emsp;2. 否则比较 key 和当前结点的键：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ key < x.key → 去左子树找<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ key > x.key → 去右子树找<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ key==x.key → 找到，返回 x.val<br>
&emsp;&emsp;查找的路径就是从根一路往下，直到命中或遇到空链接。<br>

- 3.插入put(key,val) 怎么做？<br>
&emsp;&emsp;插入和查找几乎一模一样，只不过：<br>
&emsp;&emsp;&emsp;&emsp;• 如果找到相同key→更新它的val<br>
&emsp;&emsp;&emsp;&emsp;• 如果走到null→插入新结点<br>
&emsp;&emsp;沿路径往下走→到空链接→插入→再沿路径往上更新N<br>

- 4.删除(delet)怎么做？<br>
&emsp;&emsp;例如删除 key = E：<br>

```text
        E
       / \
      C   G
     / \ / \
    A  D F  H
```

<br>

&emsp;&emsp;首先，从根节点开始比较：<br>
&emsp;&emsp;&emsp;&emsp;- key < x.key → 去左子树找。<br>
&emsp;&emsp;&emsp;&emsp;- key > x.key → 去右子树找。<br>
&emsp;&emsp;&emsp;&emsp;- key == x.key → 找到目标节点，开始删除。<br>
&emsp;&emsp;找到目标节点后，分为三种情况：<br>

情况 1：目标节点没有子节点（Leaf Node）<br>
例如删除 A：<br>

```text
         E
        / \
       C   G
      / \ / \
      A  D F  H
```

<br>

删除后：<br>

```text
     E
    / \
   C   G
    \  / \
    D  F  H
```

<br>

做法：直接删除该节点，让父节点对应的链接变成 null<br>

情况 2：目标节点只有一个子节点<br>
例如删除 C（只有一个子节点的情况）：<br>

```text
    E
    / \
   C   G
    \ / \
    D F  H
```

<br>

删除后：<br>

```text
        E
       / \
      D   G
         / \
        F   H
```

<br>

做法：让目标节点的父节点直接连接它唯一的子节点。<br>
也就是说：<br>
&emsp;&emsp;- 只有左子树 → 用左子树替代目标节点。<br>
&emsp;&emsp;- 只有右子树 → 用右子树替代目标节点。<br>

情况 3：目标节点有两个子节点<br>
例如删除 E：<br>

```text
        E
       / \
      C   G
     / \ / \
    A  D F  H
```

<br>

这种情况比较特殊，因为不能随便选择一个子节点替代 E，否则可能破坏 BST 的排序规则。<br>
通常采用以下步骤：<br>
&emsp;&emsp;1. 找到目标节点右子树中的最小节点（Minimum of Right Subtree）<br>
&emsp;&emsp;2. 用这个最小节点替代目标节点。<br>
&emsp;&emsp;3. 删除这个最小节点原来的位置。<br>
&emsp;&emsp;4. 将原目标节点的左子树连接到新节点的左边。<br>
删除后：<br>

```text
        F
       / \
      C   G
     / \   \
    A  D    H
```

<br>

为什么选择 F？<br>
因为 F 是 E 的右子树中最小的 Key：<br>
&emsp;&emsp;- F > E，所以它可以替代 E<br>
&emsp;&emsp;- F 也小于右子树中其他节点。<br>
&emsp;&emsp;- 原来的左子树仍然全部小于 F<br>
因此 BST 规则仍然成立。<br>

- 5.为什么递归？<br>
因为每个结点的left/right本质上也是一棵BST<br>
所以：<br>
&emsp;&emsp;• 查找：递归向下找 → 找到/没找到 → 返回<br>
&emsp;&emsp;• 插入：递归向下 → 插入新 node → 返回时更新每个 node 的 N<br>
递归前：向下走<br>
递归后：向上更新<br>
非常典型的树型递归<br>

- 6.BST的性能为什么好？<br>
BST 查找与插入都是对数级别的（O(log N)）<br>
这比：<br>
&emsp;&emsp;• 链表：O(N)<br>
&emsp;&emsp;• 有序数组插入：O(N)<br>
强太多。<br>

- 7.与快速排序的关系<br>
BST 的结构和快速排序非常像：<br>
&emsp;&emsp;• 根节点 = 快排的第一个 pivot<br>
&emsp;&emsp;• 左右子树 = 快排的左右子数组<br>
&emsp;&emsp;• 随机插入顺序 →和快速排序的随机 pivot 效果一样<br>
所以两者性能数学上几乎是双胞胎。<br>

## 2-3 search trees
2-3 树（2-3 Tree） 是一种平衡搜索树（Balanced Search Tree），属于 B-Tree 的特殊形式,它保证所有叶子节点都处在同一层<br>
- 为什么叫“2-3 树”？<br>
因为树中的每个节点只允许两种类型：<br>
&emsp;&emsp;① 2-节点（2-node）<br>
&emsp;&emsp;&emsp;&emsp;• 1 个关键字（key）<br>
&emsp;&emsp;&emsp;&emsp;• 2 个孩子指针（children）<br>
结构：<br>

```text
 	[key]
     /  \
  left  right
```

<br>

&emsp;&emsp;&emsp;&emsp;② 3-节点（3-node）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 2 个关键字<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 3 个孩子指针<br>
结构：<br>

```text
      [ key1 | key2 ]
      /      |       \
   left    middle    right
```

<br>

&emsp;&emsp;&emsp;&emsp;插入时节点可能分裂（split）<br>
&emsp;&emsp;&emsp;&emsp;如果插入导致节点变成4-node（临时有3个key）→就把它分裂成一个2-node+一个 2-node，并把中间的key往上送。<br>
Example:插入：10, 20, 30<br>
&emsp;&emsp;Step1：插入 10<br>
&emsp;&emsp;&emsp;&emsp;[10]<br>
&emsp;&emsp;Step2：插入 20<br>
&emsp;&emsp;&emsp;&emsp;可以放进同一个节点 → 变成 3-节点<br>
&emsp;&emsp;&emsp;&emsp;[10 | 20]<br>
&emsp;&emsp;Step3：插入 30<br>
&emsp;&emsp;&emsp;&emsp;现在成了临时 4-节点：[10 | 20 | 30] → 必须分裂！<br>
&emsp;&emsp;&emsp;&emsp;分裂规则：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 中间 key（20）上升<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 左节点 [10]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 右节点 [30]<br>
结果变成：<br>

```text
      [20]
     /    \
   [10]   [30]
```

<br>

## Red-black BSTs:
红黑树（Red-Black Tree）是一种自平衡二叉搜索树，通过颜色规则保证树高度始终接近log(n)，从而让查找、插入、删除都能在 O(log n) 时间完成<br>
- 红黑树的特点（最重要的5条）:<br>
红黑树是一棵二叉搜索树（BST），但每个节点多了一个颜色属性：红色或黑色。<br>
它必须满足 5 条性质：<br>
&emsp;&emsp;① 每个节点是红色或黑色<br>
节点有颜色标记：<br>

```text
   (10黑)
   /    \
(5红)  (15红)
```

<br>

&emsp;&emsp;&emsp;&emsp;②根节点必须是黑色<br>
&emsp;&emsp;&emsp;&emsp;③所有叶子（NULL节点）都是黑色,在理论定义中，空指针视为黑色节点。<br>
&emsp;&emsp;&emsp;&emsp;④如果一个节点是红色，它的孩子必须是黑色,这个叫不能连续两个红色节点。<br>
不允许这种情况：<br>

```text
    R
    / 
    R<-- 两个红色相连（违规！）
```

<br>

这是一条关键规则！<br>
&emsp;&emsp;&emsp;&emsp;⑤ 从任意节点到其所有叶子节点的路径上，黑色节点数相同,这种数量叫黑高（black-height）,它保证了树不会变得太歪，保持平衡性。<br>

- 插入：只需要确保“到达底部前不出现4-节点”<br>
&emsp;&emsp;• 插入算法只在沿着查找路径向下处理“临时 4-节点”→确保往下走时不会遇到满节点，没有位置插入。<br>

- 删除：必须防止删除 2-节点<br>
因为：<br>
&emsp;&emsp;• 3-节点删除一个 key → 变成 2-节点（没问题）<br>
&emsp;&emsp;• 4-节点删除一个 key → 变成 3-节点（没问题）<br>
&emsp;&emsp;• 2-节点删除唯一的 key →空节点（树结构会破坏！）<br>
所以删除时要保证：你永远不会在删除时遇到一个“要被抽空的2-节点”<br>
因此删除需要：<br>
&emsp;&emsp;• 向下 避免遇到 2-节点<br>
&emsp;&emsp;• 向上 修补在下降过程中合并出来的临时 4-节点<br>

- 2-3-4树中的自顶向下删除最小键：核心思想<br>
目标：在沿着左链向下找最小键时 永远不要遇到 2-节点，因为删除只能在叶子执行，而如果叶子只剩 1 个 key（2-节点），删除后它会变成空节点，这是非法的！<br>
为了做到这一点，需要三种操作：<br>
&emsp;&emsp;情况 1：如果左子不是 2-节点 → OK<br>
&emsp;&emsp;&emsp;&emsp;继续向下走。<br>
&emsp;&emsp;情况 2：左子是 2-节点、右兄弟不是 2-节点 → 借键<br>
&emsp;&emsp;&emsp;&emsp;从兄弟那里borrow：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 兄弟 ↓ 给父<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 父 ↓ 给左子<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 左子变成 3-节点（够删除）<br>
&emsp;&emsp;B树的平衡不是要求每个节点 key 数相同，而是叶子节点在同一层，非根节点 key 数合法，借键操作只是局部调整 key，树的高度和叶子层数不变，删除后的树仍然满足 B 树性质<br>
&emsp;&emsp;情况 3：左子和兄弟都是 2-节点 → 合并<br>
&emsp;&emsp;&emsp;&emsp;把[左子] + 父的最小键 + [兄弟]合并成一个“临时 4-节点”。<br>
&emsp;&emsp;这让父节点“掉一个键”（从 3-节点变 2-节点，或从 4-节点变 3-节点）。<br>

## LeftLeaningRedBlack
左倾红黑树（Left-Leaning Red-Black Tree，简称 LLRB）是一种特殊的二叉搜索树（BST），它通过红色和黑色链接 + 旋转 + 颜色翻转来保持树的平衡。<br>
- 1. 为什么叫「左倾」？<br>
首先，普通红黑树允许红色链接出现在左边或者右边,但左倾红黑树不允许这种右倾红色链接，红色链接必须向左倾斜。，因此叫 Left-Leaning（左倾）。<br>
- 2. 左倾红黑树的三个重要规则<br>
规则一：红色链接只能向左倾斜<br>
&emsp;&emsp;不能出现右红左黑的情况。<br>
&emsp;&emsp;错误：<br>

```text
    10
      \
      20 (RED)
```

<br>

&emsp;&emsp;需要通过 rotateLeft() 修复。<br>
&emsp;&emsp;规则二：不能出现连续两个左红链接<br>
&emsp;&emsp;&emsp;&emsp;例如：<br>

```text
       30 (BLACK)
       /
    20 (RED)
     /
  10 (RED)
```

<br>

&emsp;&emsp;&emsp;&emsp;这表示连续两个红色链接。<br>
&emsp;&emsp;&emsp;&emsp;需要通过 rotateRight() 修复。<br>
&emsp;&emsp;规则三：左右链接同时为红色时，进行颜色翻转<br>
&emsp;&emsp;&emsp;&emsp;例如：<br>

```text
       20 (BLACK)
       /       \
   10 (RED)  30 (RED)
```

<br>

&emsp;&emsp;&emsp;&emsp;这是4-node。<br>
&emsp;&emsp;&emsp;&emsp;需要我们通过flipColors(h);进行分裂。<br>

- 3. 为什么需要左倾？<br>
&emsp;&emsp;关键是：把复杂的 2-3 树结构统一表示成普通二叉树。<br>
&emsp;&emsp;普通 BST 的一个节点只能保存一个 Key<br>
&emsp;&emsp;&emsp;&emsp;例如：<br>

```text
       20
      /  \
    10    30
```

<br>

&emsp;&emsp;&emsp;&emsp;每个节点只存一个数字。<br>
&emsp;&emsp;但是在 2-3 树中，一个节点可能包含两个 Key：<br>
&emsp;&emsp;&emsp;&emsp;[10 | 20]<br>
&emsp;&emsp;&emsp;&emsp;它的意思是：<br>
&emsp;&emsp;&emsp;&emsp;- 比 10 小的值放左边。<br>
&emsp;&emsp;&emsp;&emsp;- 10 到 20 之间的值放中间。<br>
&emsp;&emsp;&emsp;&emsp;- 比 20 大的值放右边。<br>
&emsp;&emsp;&emsp;&emsp;例如：<br>

```text
             [10 | 20]
             /   |   \
            5   15   30
```

<br>

&emsp;&emsp;&emsp;&emsp;注意：[10 | 20] 只有一个节点，但是里面有两个 Key。<br>
&emsp;&emsp;普通 BST 无法直接表示这种节点,因为 BST 的一个节点只能保存一个 Key。<br>
&emsp;&emsp;所以我们需要把：[10 | 20]<br>
&emsp;&emsp;转换成两个普通 BST 节点：<br>

```text
         20
        /
       10
```

<br>

&emsp;&emsp;现在：<br>
&emsp;&emsp;&emsp;&emsp;- 20 是一个节点。<br>
&emsp;&emsp;&emsp;&emsp;- 10 是另一个节点。<br>
&emsp;&emsp;但是出现了一个问题：我们怎么告诉计算机，10 和 20 原本属于同一个 2-3 树节点，而不是两个独立的节点？这时候就需要红色链接了。<br>
&emsp;&emsp;因此，LLRB 使用红色链接来表示两个 Key 属于同一个逻辑节点：<br>

```text
       20 (BLACK)
       /
   10 (RED)
```

<br>

&emsp;&emsp;这里的 10 和 20 实际上代表一个 2-node/3-node 结构中的 3-node：[10 | 20]<br>

```text
2-3 树：          
[10 | 20]  
LLRB： 
20 (BLACK)                
/
10 (RED)
```

<br>

&emsp;&emsp;它们表达的是同一个逻辑结构。<br>
&emsp;&emsp;而且规定红色链接统一向左，避免同一个逻辑节点出现左右两种表示方式，这样就更容易实现插入、删除和查找。<br>
- 4. 三个操作分别做什么？<br>

|Java方法	     |  作用	  |      什么时候使用                   |
|---------------|-----------|------------------------------------|
|rotateLeft(h)	|  左旋	     |   右边出现红色链接，左边没有红色链接    |
|rotateRight(h)	|  右旋	     |    出现连续两个左红链接               |
|flipColors(h)	| 颜色翻转	  |    左右链接都是红色，分裂 4-node      |

## 散列表

- 散列查找的两步<br>
&emsp;&emsp;第一步：哈希函数 (Hash Function)：将任意类型的键→映射为数组索引（0到M-1）<br>
&emsp;&emsp;第二步：碰撞处理：不同键可能映射到相同索引（不可避免），必须处理冲突。<br>
- 两种方法：<br>
&emsp;&emsp;1. 拉链法（Chain/Separate Chaining）<br>
&emsp;&emsp;2. 线性探测（Linear Probing）<br>
- 一个好的哈希函数必须：<br>

|条件       |         含义                   |     
|----------|--------------------------------|     
|一致性     |    相同键→相同哈希值              |  
|高效性     |         计算快                  |
|均匀性     |    不同键尽可能均匀落在 0~M-1 上   |
&emsp;&emsp;hashCode() 的作用是：把“任意类型的对象”快速映射成一个整数，用来在哈希表中定位位置，从而实现快速查找。<br>
- 不同类型键的典型例子<br>
&emsp;&emsp;3.4.1.2 正整数的哈希：除留余数法<br>
&emsp;&emsp;&emsp;&emsp;最常用：h(k)=k%M，且M应该是素数。<br>
&emsp;&emsp;&emsp;&emsp;为什么？<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 防止“周期性”结构，例如最后几位重复、IP地址分布不均、电话区号不均等。<br>
&emsp;&emsp;3.4.1.4 字符串的哈希<br>
&emsp;&emsp;&emsp;&emsp;经典 Horner 算法：<br>

```text
Int hash=0;
for (int i=0;i<s.length();i++)
hash=(R*hash+s.charAt(i))%M;
```

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;解释：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 把字符串当成R进制整数<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 每个字符（16 位）都参与计算<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• R通常选31（小素数，不易溢出，效果好）<br>
&emsp;&emsp;&emsp;&emsp;Java的String.hashCode() 就是类似的写法。<br>
&emsp;&emsp;&emsp;&emsp;3.4.1.5 多字段组合键的哈希<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;例如Date（包含 day、month、year）：hash=((day * R + month) * R + year) % M;和字符串一样，把多字段混合成一个整数。<br>
&emsp;&emsp;&emsp;&emsp;3.4.1.6 Java规则<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Java中每个对象都有.hashCode()方法：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 如果a.equals(b)==true→必须满足a.hashCode()==b.hashCode()<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 反过来不一定（哈希碰撞）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;自定义类必须重写：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;equals()<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;hashCode()<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;否则默认使用对象地址 → 一般没意义。<br>
&emsp;&emsp;&emsp;&emsp;3.4.1.7 hashCode → 数组索引<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Java Hash Table 典型写法：(x.hashCode() & 0x7fffffff) % M;0x7fffffff 把符号位变成正数。<br>
- 拉链法Separate Chaining<br>
&emsp;&emsp;拉链法=哈希表数组的每个格子存一条链表。<br>
&emsp;&emsp;插入：<br>
&emsp;&emsp;&emsp;&emsp;1. 哈希→找到索引i<br>
&emsp;&emsp;&emsp;&emsp;2. 把键值对放入第i条链表<br>
&emsp;&emsp;查找：<br>
&emsp;&emsp;&emsp;&emsp;1. 哈希→找链表<br>
&emsp;&emsp;&emsp;&emsp;2. 在链表中顺序查找<br>
&emsp;&emsp;平均链表长度：N/M,如果M合理大（比如接近 N），链表平均长度常数级 → 查找性能优秀。<br>
&emsp;&emsp;Example:<br>
&emsp;&emsp;&emsp;&emsp;我们要把下面8个键存进一个散列表：S,E,A,R,C,H,X,M<br>
&emsp;&emsp;&emsp;&emsp;假设：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 散列表大小M=5<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 每个字符的散列值由书中给出：<br>

|字符      |      hash 值 (mod 5)       |
|---------|----------------------------|
|S        |           2                |
|E        |           0                |
|A        |           0                | 
|R        |           4                | 
|C        |           4                | 
|H        |           4                | 
|X        |           2                | 
|M        |           4                | 

&emsp;&emsp;&emsp;&emsp;步骤 1：创建 5 条链表<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;索引 0–4，每一个都先为空：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;0: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4: null<br>
&emsp;&emsp;&emsp;&emsp;步骤 2：依次插入键<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;① 插入 S，hash(S)=2<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2: S →<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;表变成：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;0: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2: S<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;② 插入 E，hash(E)=0<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;0: E →<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;变成：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;0: E<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2: S<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4: null<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;③ 插入 A，hash(A)=0<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;S与E发生冲突吗？不，因为hash(A)=0，只与E在同链表。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;链表0现在：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;0:A→E,符号表通常头插法，所以 A 在链表头部）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;④ 插入R，hash(R)=4<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4: R →<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;⑤ 插入 C，hash(C)=4<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;插入链表头：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4: C → R<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;⑥ 插入 H，hash(H)=4<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;插入链表头：4: H → C → R<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;⑦ 插入 X，hash(X)=2<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;链表 2 原本有 S，所以插入头部：2: X → S<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;⑧ 插入 M，hash(M)=4<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;添加到链表头：4: M → H → C → R<br>
&emsp;&emsp;&emsp;&emsp;最终的散列表（拉链法）<br>

|索引     |      链表内容       |
|--------|--------------------|
|0:      |          A→E       |
|1:      |          null      |
|2:      |          X→S       |
|3:      |          null      |
|4:      |        M→H→C→R     |

- 我应该使用符号表的哪种实现:<br>
&emsp;&emsp;1.散列表（Hash Table）<br>
&emsp;&emsp;&emsp;&emsp;实现示例：HashST、HashMap<br>
&emsp;&emsp;&emsp;&emsp;优点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 查找时间接近常数（O(1) 平均）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 插入也很快<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 代码简单，适合键是标准类型或可以高效散列的类型<br>
&emsp;&emsp;&emsp;&emsp;缺点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 不支持有序操作（如范围查找、排序、rank/select）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 最坏情况性能可能退化（但实际很少遇到）<br>
&emsp;&emsp;&emsp;&emsp;适用场景：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 数据量大且查找频繁（例如 DNS、文件索引、PageRank 稀疏向量）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 不需要顺序操作<br>
&emsp;&emsp;2.二叉查找树/红黑树<br>
&emsp;&emsp;&emsp;&emsp;实现示例：ST、TreeMap<br>
&emsp;&emsp;&emsp;&emsp;优点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 支持有序操作（min/max、rank/select、范围查找）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 红黑树保证最坏情况性能 O(log N)<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 不需要设计散列函数<br>
&emsp;&emsp;&emsp;&emsp;缺点：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 插入/查找平均速度比散列表慢<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 代码稍复杂<br>
&emsp;&emsp;&emsp;&emsp;适用场景：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 需要保持键有序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 需要频繁执行范围查询或排序<br>
&emsp;&emsp;3.选择原则总结<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 首选散列表：当你只关心查找/插入速度且键没有特别顺序要求时<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 首选红黑树：当你需要有序操作、最坏情况性能保证或键是长字符串且难以散列时<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 特殊场景：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 索引类用例（一个键对应多个值） → 可以在值中用 Queue 或 SET 保存所有值<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 稀疏矩阵或向量 → 使用 HashST<Integer, Double> 保存非零元素<br>
&emsp;&emsp;4.Java 标准库对应关系<br>

|数据结构        |    Java 类                                       |
|---------------|-------------------------------------------------|
|红黑树          |     TreeMap                                     |     
|拉链法散列表     |    HashMap                                      |
|线性探测散列表    |    可用 HashMap 或自己实现 LinearProbingHashST    |
