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
BST是一种数据结构，用来实现有序符号表（Ordered Symbol Table）<br>
每个结点node 包含：<br>
    • key（键）<br>
    • val（值）<br>
    • left（左子树）<br>
    • right（右子树）<br>
    • N（以该结点为根的整棵子树的结点数）<br>
BST的关键规则：左子树所有键<当前结点键<右子树所有键<br>

- 2.BST的查找get(key) 怎么做？<br>
例如查找key=K：<br>
    1. 如果当前结点是null → 没找到（未命中）<br>
    2. 否则比较 key 和当前结点的键：<br>
        ◦ key < x.key → 去左子树找<br>
        ◦ key > x.key → 去右子树找<br>
        ◦ key==x.key → 找到，返回 x.val<br>
查找的路径就是从根一路往下，直到命中或遇到空链接。<br>

- 3.插入put(key,val) 怎么做？<br>
插入和查找几乎一模一样，只不过：<br>
    • 如果找到相同key→更新它的val<br>
    • 如果走到null→插入新结点<br>
沿路径往下走→到空链接→插入→再沿路径往上更新N<br>

- 4.删除(delet)怎么做？<br>
例如删除 key = E：<br>
```text
        E
       / \
      C   G
     / \ / \
    A  D F  H
```
<br>
首先，从根节点开始比较：<br>
- key < x.key → 去左子树找。<br>
- key > x.key → 去右子树找。<br>
- key == x.key → 找到目标节点，开始删除。<br>
找到目标节点后，分为三种情况：<br>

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
       \ / \
       D F  H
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
删除后：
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
- 只有左子树 → 用左子树替代目标节点。<br>
- 只有右子树 → 用右子树替代目标节点。<br>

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
1. 找到目标节点右子树中的最小节点（Minimum of Right Subtree）<br>
2. 用这个最小节点替代目标节点。<br>
3. 删除这个最小节点原来的位置。<br>
4. 将原目标节点的左子树连接到新节点的左边。<br>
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
- F > E，所以它可以替代 E<br>
- F 也小于右子树中其他节点。<br>
- 原来的左子树仍然全部小于 F<br>
因此 BST 规则仍然成立。<br>

- 5.为什么递归？<br>
因为每个结点的left/right本质上也是一棵BST<br>
所以：<br>
    • 查找：递归向下找 → 找到/没找到 → 返回<br>
    • 插入：递归向下 → 插入新 node → 返回时更新每个 node 的 N<br>
递归前：向下走<br>
递归后：向上更新<br>
非常典型的树型递归<br>

- 6.BST的性能为什么好？<br>
BST 查找与插入都是对数级别的（O(log N)）<br>
这比：<br>
    • 链表：O(N)<br>
    • 有序数组插入：O(N)<br>
强太多。<br>

- 7.与快速排序的关系<br>
BST 的结构和快速排序非常像：<br>
    • 根节点 = 快排的第一个 pivot<br>
    • 左右子树 = 快排的左右子数组<br>
    • 随机插入顺序 →和快速排序的随机 pivot 效果一样<br>
所以两者性能数学上几乎是双胞胎。<br>
