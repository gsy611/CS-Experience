# Searching

## Symbol Table（符号表）
是一种数据结构，用于存储 Key-Value Pairs<br>
每个数据由两部分组成：<br>
- Key：键，用于识别和查找数据。<br>
- Value：值，与 Key 对应的数据。<br>
## Binary search Symbol Table
BinarySearchST：使用有序数组存储，通过二分查找寻找key,二分查找（Binary Search）非常快，但它只能在“静态、有序”的数组上使用,如果符号表需要频繁插入，就必须用更高级的结构，例如二叉查找树、红黑树或散列表,但如果你的数据不需要插入，只需要查找,例如：身份证数据库、课本给的例子、词典,那么有序数组+二分查找=最快方案

## Sequential Search Symbol Table
SequentialSearchST：使用 Linked List（链表）存储，通过从头到尾逐个查找key<br>
- 它的工作方式是：<br>
1. 从第一个元素开始<br>
2. 比较当前元素的 Key 和目标 Key<br>
3. 如果相同，找到目标<br>
4. 如果不同，继续检查下一个元素<br>
5. 如果到达末尾仍然没找到，说明 Key 不存在<br>

## 二叉查找树(BST)

- 1.什么是二叉查找树BST？<br>
BST 是一种数据结构，用来实现有序符号表（Ordered Symbol Table）<br>
每个结点node 包含：<br>
    • key（键）<br>
    • val（值）<br>
    • left（左子树）<br>
    • right（右子树）<br>
    • N（以该结点为根的整棵子树的结点数）<br>
BST的关键规则：左子树所有键<当前结点键<右子树所有键<br>
- 2.BST的查找get(key) 怎么做？
例如查找key=K：
    1. 如果当前结点是null → 没找到（未命中）
    2. 否则比较 key 和当前结点的键：
        ◦ key<x.key → 去左子树找
        ◦ key>x.key → 去右子树找
        ◦ key==x.key → 找到，返回 x.val
查找的路径就是从根一路往下，直到命中或遇到空链接。
3.插入put(key,val) 怎么做？
插入和查找几乎一模一样，只不过：
    • 如果找到相同key→更新它的val
    • 如果走到null→插入新结点
沿路径往下走→到空链接→插入→再沿路径往上更新N
4.为什么递归？
因为每个结点的left/right本质上也是一棵BST。
所以：
    • 查找：递归向下找 → 找到/没找到 → 返回
    • 插入：递归向下 → 插入新 node → 返回时更新每个 node 的 N
递归前：向下走
递归后：向上更新
非常典型的树型递归
5. BST 的性能为什么好？
BST 查找与插入都是对数级别的（O(log N)）
这比：
    • 链表：O(N)
    • 有序数组插入：O(N)
强太多。
6. 与快速排序的关系
BST 的结构和快速排序非常像：
    • 根节点 = 快排的第一个 pivot
    • 左右子树 = 快排的左右子数组
    • 随机插入顺序 →和快速排序的随机 pivot 效果一样
所以两者性能数学上几乎是双胞胎。
