# 各种sorting algorithms

## Selection Sort
- Definition:Selection sort repeatedly selects the smallest (or largest) element from the unsorted part of the array and swaps it with the first unsorted element<br>

|轮次 | i(当前要放最小值的位置)   | 未排序部分      | 找到最小值       |交换操作              | 数组状态
|---|---|---|---|---|---|
| 1     |0                     |8 4 6 2 7       |2       |'swap arr[0]<->arr[3]      |2 4 6 8 7
| 2     |1                     |4 6 8 7         |4       |'swap arr[1]<->arr[1]      |2 4 6 8 7
| 3     |2                     |6 8 7           |6       |'swap arr[2]<->arr[2]      |2 4 6 8 7
| 4     |3                     |8 7             |7       |'swap arr[3]<->arr[4]      |2 4 6 7 8
| 5     |4                     |8               |8                无                 |2 4 6 7 8

## Insertion Sort
- 定义：插入排序通过将每个新元素插入到其正确位置，一次一个元素地构建数组的有序部分。它将当前元素与有序部分中的元素进行比较，并将较大的元素向右移动。<br>

- 假设数组为 A = [5, 2, 4, 6, 1, 3]。<br>
步骤：<br>
&emsp;&emsp;1. 初始状态，第一元素5认为是已排序区 [5]<br>
&emsp;&emsp;2. 取第二元素2，将它插入已排序区[5]→[2,5]。<br>
&emsp;&emsp;3. 取第三元素4，插入[2,5]→[2,4,5]。<br>
&emsp;&emsp;4. 取第四元素6，插入[2,4,5]→[2,4,5,6]。<br>
&emsp;&emsp;5. 取第五元素1，插入[2,4,5,6]→[1,2,4,5,6]。<br>
&emsp;&emsp;6. 取第六元素3，插入[1,2,4,5,6]→[1,2,3,4,5,6]。<br>
每次插入都是找到合适的位置，保证左边有序。<br>

## Shell sorting
- 定义：希尔排序是插入排序的改进版。它的工作原理是先比较相距较远的元素，然后逐渐缩小元素之间的间距，直到列表排序完成<br>
- Core Idea：Divide the array into groups using a gap, sort each group, and gradually reduce the gap until it becomes 1.<br>
- Basic Steps:<br>
&emsp;&emsp;1. Choose a gap value (usually n/2, where n is the array length).<br>
&emsp;&emsp;2. Divide the array into groups according to the gap.<br>
&emsp;&emsp;3. Perform insertion sort within each group.<br>
&emsp;&emsp;4. Reduce the gap (usually gap = gap / 2).<br>
&emsp;&emsp;5. Repeat the process until gap = 1<br>
- 例子<br>
数组：8 5 3 7 6 2 9<br>
数组长度n = 7<br>
所以：gap = n/2 = 3<br>
&emsp;&emsp;第一轮 gap = 3(数组按间隔3分组)<br>
&emsp;&emsp;&emsp;&emsp;组1: 8 7 9<br>
&emsp;&emsp;&emsp;&emsp;组2: 5 6<br>
&emsp;&emsp;&emsp;&emsp;组3: 3 2<br>
&emsp;&emsp;&emsp;&emsp;组1排序（插入排序）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;8 7 9<br>
&emsp;&emsp;&emsp;&emsp;比较 7 和 8<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;7 8 9<br>
&emsp;&emsp;&emsp;&emsp;组2排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;5 6<br>
&emsp;&emsp;&emsp;&emsp;已经有序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;5 6<br>
&emsp;&emsp;&emsp;&emsp;组3排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3 2<br>
&emsp;&emsp;&emsp;&emsp;排序后<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 3<br>
&emsp;&emsp;&emsp;&emsp;第一轮结束数组<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;7 5 2 8 6 3 9<br>
&emsp;&emsp;第二轮 gap = 1<br>
&emsp;&emsp;&emsp;&emsp;gap = 3/2 = 1时，就变成普通插入排序。<br>
&emsp;&emsp;&emsp;&emsp;当前数组：7 5 2 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;Pass1 插入5<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;7 5 2 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;↓<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;5 7 2 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;Pass2 插入2<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;5 7 2 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;↓<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 5 7 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;Pass3 插入8<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 5 7 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;不变<br>
&emsp;&emsp;&emsp;&emsp;Pass4 插入6<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 5 7 8 6 3 9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;↓<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 5 6 7 8 3 9<br>
&emsp;&emsp;&emsp;&emsp;Pass5 插入3<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 5 6 7 8 3 9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;↓<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 3 5 6 7 8 9<br>
&emsp;&emsp;&emsp;&emsp;Pass6 插入9<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;不变<br>
&emsp;&emsp;&emsp;&emsp;最终结果:<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2 3 5 6 7 8 9<br>

## Merge sorting:
- 定义：将两个有序数组合并成一个更大的有序数组。这一操作直接引出了一种简单的递归排序方法，称为归并排序：对数组进行排序，将其分成两半，分别对这两半进行递归排序，然后合并结果。<br>
- 原地归并排序（in-place merge）：<br>
假设有数组：<br>
[8, 3, 5, 2, 9, 1]<br>
&emsp;&emsp;① 分（Divide）<br>
&emsp;&emsp;&emsp;&emsp;不断把数组一分为二：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;[8,3,5]   [2,9,1]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;[8] [3,5] [2] [9,1]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;[3] [5]   [9] [1]<br>
&emsp;&emsp;② 治（Conquer）<br>
&emsp;&emsp;&emsp;&emsp;每个小数组（只有1个元素）默认是有序的<br>
&emsp;&emsp;③ 合（Merge）关键步骤<br>
&emsp;&emsp;&emsp;&emsp;把两个有序数组合并成一个有序数组：<br>
例如：<br>
[3] + [5] → [3,5]<br>
[8] + [3,5] → [3,5,8]<br>
最终：<br>
[1,2,3,5,8,9]<br>
核心：合并操作（最重要）<br>
如何合并两个有序数组？<br>
例如：<br>
A = [3,5,8]<br>
B = [1,2,9]<br>
用两个指针比较：<br>
&emsp;&emsp;• 3 和 1 → 取 1 <br>
&emsp;&emsp;• 3 和 2 → 取 2 <br>
&emsp;&emsp;• 3 和 9 → 取 3 <br>
&emsp;&emsp;• 5 和 9 → 取 5 <br>
&emsp;&emsp;• 8 和 9 → 取 8 <br>
&emsp;&emsp;• 最后剩 9 <br>
结果：<br>
[1,2,3,5,8,9]<br>

口诀：<br>
左边小 → i走 <br>
右边小 → 插进去（然后 i、j 一起走）<br>

- 自顶向下的归并排序（Top-down Merge Sort）：<br>

原始数组：E A S Y Q U E S T I O N<br>

递归分解（Divide）<br>
不断对半分：<br>
E A S Y Q U E S T I O N<br>
→ E A S Y Q U | E S T I O N<br>
→ E A S | Y Q U | E S T | I O N<br>
→ E A | S | Y Q | U | E S | T | I O | N<br>
→ E | A | S | Y | Q | U | E | S | T | I | O | N<br>

开始归并（Merge）<br>
从最小开始两两合并 <br>
Step 1（单个 → 两个）<br>
&emsp;&emsp;E + A → A E<br>
&emsp;&emsp;Y + Q → Q Y<br>
&emsp;&emsp;E + S → E S<br>
&emsp;&emsp;I + O → I O<br>
数组变为：<br>
&emsp;&emsp;A E | S | Q Y | U | E S | T | I O | N<br>
Step 2（继续合并）<br>
&emsp;&emsp;A E + S → A E S<br>
&emsp;&emsp;Q Y + U → Q U Y<br>
&emsp;&emsp;E S + T → E S T<br>
&emsp;&emsp;I O + N → I N O<br>
数组变为：<br>
&emsp;&emsp;A E S | Q U Y | E S T | I N O<br>
Step 3（更大块合并）<br>
&emsp;&emsp;A E S + Q U Y → A E Q S U Y<br>
&emsp;&emsp;E S T + I N O → E I N O S T<br>
数组变为：<br>
&emsp;&emsp;A E Q S U Y | E I N O S T<br>
Step 4（最终合并）<br>
&emsp;&emsp;A E Q S U Y + E I N O S T → A E E I N O Q S S T U Y<br>
最终结果<br>
&emsp;&emsp;A E E I N O Q S S T U Y<br>

## Quick sorting
- 定义：选一个数，把比它小的放左边，比它大的放右边，然后对左右继续做同样的事<br>
- 假设数组：<br>
[7, 3, 9, 2, 6]<br>
步骤 1：选 pivot<br>
&emsp;&emsp;常见选择：第一个、最后一个、中间、或随机。<br>
&emsp;&emsp;这里选 7。<br>
步骤 2：划分成左右两部分<br>
&emsp;&emsp;• 小于 7：[3, 2, 6]<br>
&emsp;&emsp;• 大于 7：[9]<br>
步骤 3：递归排序左右<br>
&emsp;&emsp;继续对 [3, 2, 6] 做快速排序，对 [9] 不用做（只有一个元素）<br>
&emsp;&emsp;最终合并（不是 merge，只是左右排好了就自然连起来）<br>
&emsp;&emsp;结果：[2, 3, 6, 7, 9]<br>

## priority-queue client
- 优先队列的作用是：随时插入数据，随时取出当前最大（或最小）元素<br>
- 优先队列的本质是：每次弹出“优先级最高”的事件<br>
- 堆（Heap）是什么：<br>
&emsp;&emsp;• 堆是一种特殊的完全二叉树<br>
&emsp;&emsp;&emsp;&emsp;◦ 完全二叉树：除了最后一层，其他层都满，最后一层从左到右依次填充<br>
&emsp;&emsp;• 堆的特点：<br>
&emsp;&emsp;&emsp;&emsp;1. 树形结构方便用数组表示<br>
&emsp;&emsp;&emsp;&emsp;2. 节点有顺序性质（最大堆或最小堆）<br>
堆常用于实现优先队列、堆排序等算法<br>
- 堆的 API 通常包含：<br>
&emsp;&emsp;• insert() 插入元素<br>
&emsp;&emsp;• max() 只查看最大值（不删除）<br>
&emsp;&emsp;• delMax() 删除最大值<br>

|类型     |       根节点     |     应用场景               |
|最大堆   |      最大元素     |   任务调度 → 取最高优先级任务 |
|最小堆   |      最小元素     |  事件模拟 → 取最早发生事件    |

- 最大堆（Max Heap）<br>
&emsp;&emsp;• 定义：每个节点的值 ≥ 它的左右孩子节点<br>
&emsp;&emsp;• 性质：<br>
&emsp;&emsp;&emsp;&emsp;◦ 根节点是 最大值<br>
&emsp;&emsp;&emsp;&emsp;◦ 子树仍然是最大堆<br>
&emsp;&emsp;• 示例（数组表示 [90, 15, 10, 7, 12, 2, 7]）：<br>
       
```text
         90
       /     \
     15      10
     /  \     /  \
    7    12   2   7
```

<br>
&emsp;&emsp;• 根节点 90 ≥ 15 和 10 → 最大堆性质成立<br>

- 最小堆（Min Heap）<br>
&emsp;&emsp;• 定义：每个节点的值 ≤ 它的左右孩子节点<br>
&emsp;&emsp;• 性质：<br>
&emsp;&emsp;&emsp;&emsp;◦ 根节点是 最小值<br>
&emsp;&emsp;&emsp;&emsp;◦ 子树仍然是最小堆<br>
&emsp;&emsp;• 示例（数组表示 [2, 7, 10, 15, 12, 90, 7]）：<br>

```text
        2
       / \
      7   10
     / \  / \
   15 12 90  7
```

<br>
&emsp;&emsp;• 根节点 2 ≤ 7 和 10 → 最小堆性质成立<br>

- 什么是上浮（swim）？<br>
场景：你往堆里插入一个新元素。<br>
它最初放在数组（树）底部,插入后放在最后一层的最后一个位置<br>

```text
      40
     /   \
   30     20
  /
50   ← 插入的位置
```

<br>
但这个新来的元素可能比它的父节点更大 → 违反了 “父 ≥ 子”。<br>
所以要 往上浮，一路跟父节点比较，谁大谁上去。<br>

- 什么是下沉（sink）？<br>
场景：删除堆顶（最大值）时用到。<br>
删除根节点后，我们会把最后一个节点移到根位置：<br>

```text
   10        ← 移上来的值很小
 /    \
30    20
```

<br>
但现在根节点太小，不满足 “父 ≥ 子”,所以它要 往下沉，与两个子节点中较大的那个交换，直到正确位置<br>