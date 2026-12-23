# string

## 字符串排序

- 1.键索引计数法（Key-Indexed Counting）<br>
&emsp;&emsp;• 用途：适合小整数键的排序，比如学生分组、短整数标号等。<br>
&emsp;&emsp;• 核心思想：<br>
&emsp;&emsp;&emsp;&emsp;1. 频率统计：统计每个键出现的次数，存入count[]数组。<br>
&emsp;&emsp;&emsp;&emsp;2. 频率转换为索引：将每个键的频率累加，得到该键在排序结果中的起始索引。<br>
&emsp;&emsp;&emsp;&emsp;3. 数据分类：遍历原数组，根据索引将元素移动到辅助数组aux[]中。<br>
&emsp;&emsp;&emsp;&emsp;4. 回写：将辅助数组复制回原数组。<br>
&emsp;&emsp;• 特点：<br>
&emsp;&emsp;&emsp;&emsp;◦ 稳定排序：如果两个元素的键相同，那么排序之后它们的相对顺序保持不变。<br>
&emsp;&emsp;&emsp;&emsp;◦ 线性时间：访问数组次数约为 N + R，突破了比较排序的 NlogN 下限。<br>
&emsp;&emsp;• 适用场景：键值范围小且已知，数组或列表大小较大时非常高效。<br>
&emsp;&emsp;• 举例：<br>
&emsp;&emsp;&emsp;&emsp;1.假设有一组学生，每个学生有一个年级编号：<br>

```text
学生	年级编号
Alice	2
Bob	    1
Charlie	3
David	2
Eve	    1
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;现在希望按照年级编号从小到大排序。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;普通排序可能需要不断比较两个学生的编号。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;但这里有一个特点：键（Key）的范围很小，而且提前知道。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;例如年级编号只有 1、2、3。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;那么我们可以直接统计每个编号出现多少次，不需要比较元素。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;这就是 Key-Indexed Counting 的核心思想。<br>

&emsp;&emsp;&emsp;&emsp;2. 四个步骤<br>

```text
假设原始数组：
[Alice(2), Bob(1), Charlie(3), David(2), Eve(1)]
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;这里：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- N = 5：元素数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- R = 3：键的范围（编号 1、2、3）。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;第一步：频率统计（Frequency Count）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;统计每个键出现的次数。<br>

```text
键	出现次数
1	2
2	2
3	1
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;得到：count = [2, 2, 1]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;注意：实际算法通常会使用 R+1 长度的数组，以便进行下一步的索引转换。<br>

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;第二步：频率转换为索引（Cumulative Count）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;我们需要知道：每个键应该从排序数组的哪个位置开始存放<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;原始数组有 5 个位置：<br>

```text
索引：  0   1   2   3   4
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;根据频率：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- 键 1 有两个元素，占据索引 0、1。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- 键 2 有两个元素，占据索引 2、3。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- 键 3 有一个元素，占据索引 4。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;因此：<br>

```text
键	起始索引
1	0
2	2
3	4
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;得到：count = [0, 2, 4]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;这里的 count 已经不再表示出现次数，而是表示每种键对应的起始位置。<br>

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;第三步：数据分类（Distribution）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;遍历原数组，把每个元素放入辅助数组 aux[] 对应的位置。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;例如：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Alice(2)-Alice 的键是 2。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;查找：count[2]-对应的起始位置是 2。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;所以：aux[2] = Alice(2);<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;然后更新该键的下一个可用位置：count[2]++;<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;接下来继续处理其他学生。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;最终得到：aux = [Bob(1), Eve(1), Alice(2), David(2), Charlie(3)]<br>

&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;第四步：回写（Copy Back）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;将辅助数组复制回原数组：<br>

```text
for (int i = 0; i < N; i++) {
    a[i] = aux[i];
}
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;最终排序完成。<br>

&emsp;&emsp;&emsp;&emsp;3.为什么它是稳定排序？<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;稳定排序（Stable Sort）指的是：如果两个元素的键相同，那么排序之后它们的相对顺序保持不变。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;例如：<br>

```text
原始：
Alice(2), Bob(1), Charlie(2)
```

<br>

```text
排序后：
Bob(1), Alice(2), Charlie(2)
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Alice 原本在 Charlie 前面，排序后仍然在前面。这是因为算法按照原数组从左到右遍历，并依次将相同键的元素放入对应位置。<br>

&emsp;&emsp;&emsp;&emsp;4.时间复杂度<br>

```text
操作	时间复杂度
频率统计	O(N + R)
索引转换	O(R)
数据分类	O(N)
回写	   O(N)
```

<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;总体：[O(N+R)]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;其中：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- N：元素数量。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;- R：键值范围。，当 R 相对较小时，效率非常高。<br>

- 2.低位优先字符串排序（LSD, Least Significant Digit）<br>
&emsp;&emsp;• 原理：从字符串的最右边字符开始，逐位向左排序，每次使用键索引计数法。<br>
&emsp;&emsp;• 特点：<br>
&emsp;&emsp;&emsp;&emsp;◦ 适合定长字符串（长度相同的字符串）。<br>
&emsp;&emsp;&emsp;&emsp;◦ 稳定性重要：保证已经排序的低位不会被高位排序打乱。<br>
&emsp;&emsp;&emsp;&emsp;◦ 应用示例：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 电话号码、车牌号、银行账号等定长字符串排序。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 经典的卡片打孔机和扑克牌排序。<br>
&emsp;&emsp;• 时间复杂度：<br>
&emsp;&emsp;&emsp;&emsp;◦ 对 N 个长度为 W 的字符串，访问数组次数约为 ~7WN + 3WR，使用的额外空间为 N+R。<br>
&emsp;&emsp;示例<br>
&emsp;&emsp;&emsp;&emsp;• 排序数组 [170, 45, 75, 90, 802, 24, 2, 66]<br>
&emsp;&emsp;&emsp;&emsp;• LSD 基数排序：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 先按个位排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 再按十位排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3. 再按百位排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;4. 逐步得到有序数组<br>

- 3.高位优先字符串排序（MSD, Most Significant Digit）<br>
&emsp;&emsp;• 原理：<br>
&emsp;&emsp;&emsp;&emsp;◦ 从字符串的最左边字符开始排序。<br>
&emsp;&emsp;&emsp;&emsp;◦ 用键索引计数法对首字符排序后，将每个首字符相同的子数组递归排序（忽略首字符）。<br>
&emsp;&emsp;&emsp;&emsp;◦ 递归切分类似快速排序，但切分基于字符而不是整体比较。<br>
&emsp;&emsp;• 处理变长字符串：<br>
&emsp;&emsp;&emsp;&emsp;◦ 字符串结束位置约定：末尾字符视为比任何字母都小，保证排序正确。<br>
&emsp;&emsp;&emsp;&emsp;◦ 对短字符串或已处理完的字符串，不再递归。<br>
&emsp;&emsp;• 优化策略：<br>
&emsp;&emsp;&emsp;&emsp;◦ 小型子数组：当子数组很小（如 ≤ M）时，用插入排序提高效率。<br>
&emsp;&emsp;&emsp;&emsp;◦ 等值键处理：大量相同前缀的字符串可能导致递归开销大，需要优化。<br>
&emsp;&emsp;• 性能特点：<br>
&emsp;&emsp;&emsp;&emsp;◦ 对随机字符串，通常只需检查前几个字符即可完成排序。<br>
&emsp;&emsp;&emsp;&emsp;◦ 对较大字母表（如 Unicode）可能消耗较多空间和时间。<br>
&emsp;&emsp;&emsp;&emsp;◦ 使用辅助数组aux[]和频率数组count[]<br>
&emsp;&emsp;• 典型使用场景<br>
&emsp;&emsp;&emsp;&emsp;1. 不同长度整数排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 百位数、十位数、个位数长度不同<br>
&emsp;&emsp;&emsp;&emsp;2. 字符串排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 按字典序（首字母先排）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 单词、姓名排序<br>
&emsp;&emsp;&emsp;&emsp;3. 递归分组排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 每个高位分组内部再排序低位<br>
&emsp;&emsp;&emsp;&emsp;4. 大数据集合分组处理<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ MSD 可快速排除大部分无关元素，提高效率<br>
&emsp;&emsp;• 示例<br>
&emsp;&emsp;&emsp;&emsp;• 排序数组 [170, 45, 75, 90, 802, 24, 2, 66]<br>
&emsp;&emsp;&emsp;&emsp;• MSD 基数排序：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. 先按百位分组（最高位）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. 再按十位、个位排序<br>
&emsp;&emsp;&emsp;&emsp;• 类似快速排序的分治思想<br>

- 4.LSD vs MSD<br>

|特性             |           LSD               |              MSD                                  |
|-----------------|----------------------------|---------------------------------------------------|
|排序方向          |         右→左                 |           左→右                                  |
|适用场景          |          定长字符串            |            变长字符串                             |
|方法             |   每轮使用键索引计数法，遍历 W 次  |     递归切分子数组，每次用首字符切分                 |
|稳定性            |           必须稳定             |           稳定性由实现决定                        |
|特点              |      简单直接、线性时间         |     可提前停止、只检查必要字符，但对小数组或大字母表需优化|

- 5.三向字符串快速排序<br>
&emsp;&emsp;1.背景与动机<br>
&emsp;&emsp;&emsp;&emsp;• 问题：MSD 高位优先字符串排序在大量字符串有相同前缀时效率低，因为每轮切分只按首字符分组，递归开销大。<br>
&emsp;&emsp;&emsp;&emsp;• 目标：加快这种“重复前缀多”的字符串排序，减少不必要的比较和递归。<br>
&emsp;&emsp;2. 核心思想：三向切分<br>
&emsp;&emsp;三向字符串快速排序借鉴**三向快速排序（Dutch National Flag）**的思想，对字符串的当前比较字符 d 做 三分切分：<br>
&emsp;&emsp;&emsp;&emsp;1. 小于 v 的字符组 → 递归排序<br>
&emsp;&emsp;&emsp;&emsp;2. 等于 v 的字符组 → 递归排序 下一位字符 d+1<br>
&emsp;&emsp;&emsp;&emsp;3. 大于 v 的字符组 → 递归排序<br>
&emsp;&emsp;&emsp;&emsp;这里的 v 是当前子数组首元素在第 d 个字符的值。<br>
&emsp;&emsp;3. 排序流程<br>
&emsp;&emsp;&emsp;&emsp;1. 选择子数组的第 d 个字符的基准值 v（通常是首元素的第 d 个字符）。<br>
&emsp;&emsp;&emsp;&emsp;2. 扫描子数组，将字符串划分成三部分（<v, =v, >v）。<br>
&emsp;&emsp;&emsp;&emsp;3. 对 <v 和 >v 部分继续在 同一字符位置 d 递归排序。<br>
&emsp;&emsp;&emsp;&emsp;4. 对 =v 部分，递归到下一字符位置 d+1 排序。<br>
&emsp;&emsp;&emsp;&emsp;5. 递归结束条件：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 子数组长度 ≤ M（小数组切换到插入排序）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 字符串长度 ≤ 当前比较字符位置（字符串已结束）<br>
&emsp;&emsp;4. 优势<br>
&emsp;&emsp;&emsp;&emsp;• 避免重复比较前缀：相同前缀的字符串只比较一次，不像 MSD 每轮递归都重新统计频率。<br>
&emsp;&emsp;&emsp;&emsp;• 效率高：在实际文本（如英文单词、URL、名字）排序中，前缀重复很常见，这种方法比 MSD 更快。<br>
&emsp;&emsp;&emsp;&emsp;• 空间节省：原地排序（in-place），只需少量额外变量，不像 MSD 每轮都需要完整辅助数组。<br>
&emsp;&emsp;5.示例数组<br>

```text
["she", "sells", "sea", "shells", "by", "the", "seashore"]
```

&emsp;&emsp;&emsp;&emsp;• 初始字符索引 d = 0（即首字符比较）<br>
&emsp;&emsp;&emsp;&emsp;• 枢轴（pivot）选择第一个字符串 "she" 的首字符 → 's'<br>
&emsp;&emsp;&emsp;&emsp;初始<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Array: ["she", "sells", "sea", "shells", "by", "the", "seashore"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;Pivot char at d=0: 's'<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 分成三组：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1. < 's' → ["by", "the"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2. = 's' → ["she", "sells", "sea", "shells", "seashore"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;3. > 's' → []（无）<br>
&emsp;&emsp;&emsp;&emsp;递归处理<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;1️.<'s'组["by", "the"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• d=0，pivot char 'b'<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• < → []<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• = → ["by"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• > → ["the"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 合并 → ["by", "the"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;2️.= 's' 组 ["she", "sells", "sea", "shells", "seashore"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• d=1（第二个字符）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• pivot char "she"[1] = 'h'<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 按 d=1 分组：<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ < 'h' → ["sells", "sea"] （第二个字符分别是 'e' 和 'e'）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ = 'h' → ["she", "shells"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ > 'h' → ["seashore"]<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 递归继续处理每个子组，d+1 继续比较下一个字符<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;最终排序结果<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;["by", "sea", "seashore", "sells", "she", "shells", "the"]<br>

- 6.字符串排序算法的选择<br>
&emsp;&emsp;1.影响算法选择的关键因素,选择字符串排序算法主要取决于以下几个因素：<br>
&emsp;&emsp;&emsp;&emsp;1. 字符串长度<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 定长字符串：低位优先（LSD）排序效率高，因为可以按固定字符位置多轮排序。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 变长字符串：高位优先（MSD）或三向字符串快速排序更合适，因为可以递归处理不同长度的子串。<br>
&emsp;&emsp;&emsp;&emsp;2. 字母表大小（R）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 小字母表（如 DNA 序列，R=4） → LSD/MSD 都效率不错。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 大字母表（如 Unicode，R=65536） → 高位优先可能需要优化，否则初始化频率数组和递归开销大。<br>
&emsp;&emsp;&emsp;&emsp;3. 输入规模（N）<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 大规模数据 → LSD 或三向字符串快速排序可以线性或近线性处理。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 小规模数据 → 简单的插入排序或快速排序可能更快，避免复杂递归和额外数组开销。<br>
&emsp;&emsp;&emsp;&emsp;4. 前缀重复情况<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 前缀重复少 → LSD 或 MSD 都表现良好。<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 前缀重复多 → 三向字符串快速排序更高效，因为它能避免重复比较前缀。<br>
&emsp;&emsp;2.算法选择原则<br>
&emsp;&emsp;&emsp;&emsp;1. 短、定长、字母表小 → LSD<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 简单、稳定，直接按每个字符进行多轮排序。<br>
&emsp;&emsp;&emsp;&emsp;2. 变长字符串、字母表较大 → MSD<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 递归切分，按高位字符分组，处理长度不同的字符串。<br>
&emsp;&emsp;&emsp;&emsp;3. 大量前缀相同 → 三向字符串快速排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 三分切分避免重复比较，适合自然语言文本或 URL 排序。<br>
&emsp;&emsp;&emsp;&emsp;4. 小数组 → 插入排序<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;◦ 避免递归开销，小数组直接用插入排序更快。<br>
&emsp;&emsp;关键概念<br>
&emsp;&emsp;&emsp;&emsp;• 稳定性：排序过程中保持相同键的原有顺序，LSD 依赖稳定性，MSD 在递归排序中保持顺序。<br>
&emsp;&emsp;&emsp;&emsp;• 辅助数组：LSD 每轮需要辅助数组，MSD 可共用一个辅助数组。<br>
&emsp;&emsp;&emsp;&emsp;• 小数组优化：对 MSD，切换到插入排序可大幅提升效率。<br>
&emsp;&emsp;&emsp;&emsp;• 随机字符串模型：实际性能通常只需检查前几个字符，不必扫描整个字符串。<br>

- 7.总结理解：<br>
• 键索引计数法是字符串排序的基础方法。<br>
• LSD 适合定长字符串、从右往左排序。<br>
• MSD 适合变长字符串、从左往右排序，通过递归处理子数组。<br>
• 高效的字符串排序不仅要考虑时间复杂度，还要考虑稳定性、字母表大小、小数组优化和等值键处理。<br>
• 三向字符串快速排序是 MSD 的改进版：<br>
• 针对 重复前缀多 的字符串集合；<br>
• 使用 三分切分思想减少递归和比较；<br>
• 保持高效、节省空间，尤其适合大规模文本排序。<br>
• 没有万能的排序算法，根据字符串特性（长度、字母表大小、前缀重复）和数据规模选择算法。<br>
• LSD、MSD、三向快速排序各有优势：<br>
&emsp;&emsp;◦ LSD：定长字符串线性排序<br>
&emsp;&emsp;◦ MSD：变长字符串，高位优先，适合大字母表<br>
&emsp;&emsp;◦ 三向快速排序：前缀重复多的字符串集合，高效<br>

## 单词查找树

- 一、这一节整体在讲什么？<br>
当“键是字符串”时，利用“字符结构”本身，可以做出比通用查找结构（BST、红黑树、哈希表）更快、更强的查找算法。<br>
这些算法是现代：<br>
&emsp;&emsp;• 搜索引擎<br>
&emsp;&emsp;• 自动补全<br>
&emsp;&emsp;• 拼写检查<br>
&emsp;&emsp;• 路由、URL、DNA、词典<br>
的基础设施级算法。<br>

- 二、为什么字符串需要“专用查找结构”？<br>
通用符号表的问题<br>
第 3 章的方法（BST、红黑树、哈希）：<br>
&emsp;&emsp;• 把字符串当成不可分的整体<br>
&emsp;&emsp;• 每次比较 = 比较整个字符串（多个字符）,字符串越长，比较越慢<br>
Trie 的核心思想（革命点）：不要“比较字符串”，而是“按字符走路径”<br>
结果是：<br>
&emsp;&emsp;• 查找命中时间 ∝ 字符串长度<br>
&emsp;&emsp;• 查找未命中 → 很快失败（只检查少量字符）<br>
&emsp;&emsp;• 和表中 键的数量几乎无关<br>
这在算法上是一个极其罕见、极其强的保证<br>

- 三、单词查找树（Trie）到底是什么？
1.结构本质<br>
&emsp;&emsp;• 每一层：对应字符串的一个字符位置<br>
&emsp;&emsp;• 每个结点：<br>
&emsp;&emsp;&emsp;&emsp;◦ 有 R 条链接（R = 字母表大小）<br>
&emsp;&emsp;&emsp;&emsp;◦ 一个 val（表示“是否有键在这里结束”）<br>
&emsp;&emsp;• 从根到某个结点的一条路径 = 一个字符串前缀<br>
&emsp;&emsp;• 关键点：<br>
&emsp;&emsp;&emsp;&emsp;• 树里不显式存字符串<br>
&emsp;&emsp;&emsp;&emsp;• 字符“隐含在路径中”<br>

2.值存在哪里？<br>
一个键的值，存放在“最后一个字符对应的结点”中，这导致一个重要结论：<br>
&emsp;&emsp;• 有结点 ≠ 有键<br>
&emsp;&emsp;• val == null 的结点只是“中间路径”<br>

3.举例：插入 "cat" 和 "car"<br>

```text
根
│
c
│
a
├─ t (val = X)  ← "cat" 的结尾
└─ r (val = Y)  ← "car" 的结尾

```

<br>

c 结点：存在，但 val=null → 仅表示有从 c 开始的前缀<br>
a 结点：存在，但 val=null → 仅表示有从 ca 开始的前缀<br>
t 结点：val=1 → 单词 "cat" 在此结束<br>
r 结点：val=1 → 单词 "car" 在此结束<br>
&emsp;&emsp;• 每个结点有 R 条链接<br>
&emsp;&emsp;&emsp;&emsp;◦ R = 字母表大小（比如英文 26 个字母）<br>
&emsp;&emsp;&emsp;&emsp;◦ 每条链接对应一个可能的字符<br>
&emsp;&emsp;• 每个结点有一个 val<br>
&emsp;&emsp;&emsp;&emsp;◦ 用来表示：是否有单词在这里结束<br>
&emsp;&emsp;&emsp;&emsp;◦ 如果 val == null → 说明这个结点只是路径的一部分，不是完整单词<br>
&emsp;&emsp;• 从根到某个结点的一条路径 = 一个字符串前缀<br>
&emsp;&emsp;&emsp;&emsp;◦ "ca" 是 "cat" 和 "car" 的公共前缀<br>
&emsp;&emsp;&emsp;&emsp;◦ "cat" 的完整路径到结点 t<br>
Trie 中的值存放在哪里？<br>
&emsp;&emsp;• 键（完整单词）的值 → 存放在最后一个字符对应的结点<br>
&emsp;&emsp;• 示例：插入单词 "cat" 的意思：<br>
&emsp;&emsp;&emsp;&emsp;- c -> a -> t<br>
&emsp;&emsp;&emsp;&emsp;- t 结点的 val = X（表示这个结点是一个完整单词）<br>
&emsp;&emsp;&emsp;&emsp;- c、a 结点的 val = null（只是路径）<br>
“有结点 ≠ 有键” 的意思<br>
&emsp;&emsp;• Trie 中的每个结点不一定表示完整单词<br>
&emsp;&emsp;• 结点存在只是因为路径需要<br>
&emsp;&emsp;• 示例：<br>
&emsp;&emsp;&emsp;&emsp;插入 "cat" → c → a → t<br>
&emsp;&emsp;&emsp;&emsp;插入 "car" → c → a → r<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 结点 c、a：存在，但 val = null → 它们只是中间路径<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;• 结点 t、r：存在且 val != null → 这里有完整单词<br>

- 四、Trie 能天然支持哪些“超能力”？<br>
这是 Trie 相比 BST / Hash 的最大优势：<br>
1.最长前缀匹配<br>
输入：shellsort<br>
返回：shells<br>
非常适合：<br>
&emsp;&emsp;• 路由匹配<br>
&emsp;&emsp;• 命令行补全<br>
&emsp;&emsp;• URL 解析<br>

2.前缀搜索<br>
前缀：she<br>
结果：she, shells, shelter...<br>
自动补全的本质<br>

3.通配符匹配<br>
模式：s.e<br>
结果：she, see<br>
Trie 可以天然 DFS 出所有可能<br>

- 五、Trie 的性能结论（非常重要）<br>

|符号	     |               含义                            |
|-----------|-----------------------------------------------|
|N	        |            Trie 中存储的键的数量                 |
|R	        |            字母表大小，例如英文小写字母 R = 26     |
|L	        |            当前要查找的字符串长度                 |

<br>
1.时间复杂度（核心优势）<br>
&emsp;&emsp;• 查找 / 插入<br>
&emsp;&emsp;&emsp;&emsp;◦ 最多访问：键长度 + 1<br>
&emsp;&emsp;&emsp;&emsp;◦ 与键的数量 N 无关<br>
&emsp;&emsp;&emsp;&emsp;◦ T(L)=O(L)<br>
&emsp;&emsp;• 未命中查找:要找的字符串不存在。<br>
&emsp;&emsp;&emsp;&emsp;◦ 平均只检查 log_R N 个结点<br>
&emsp;&emsp;&emsp;&emsp;◦ 实际非常快（常常 3~4 步就失败）<br>
这是 Trie 能支撑“海量数据”的原因<br>

2.空间复杂度（最大问题）<br>
问题出在这里<br>
&emsp;&emsp;• 每个结点都有 R 条链接<br>
&emsp;&emsp;• 大字母表（ASCII / Unicode） → 空指针爆炸<br>
结论：R 向 Trie 非常快，但非常吃内存<br>

- 六、Trie 的适用与不适用场景<br>
适合<br>
&emsp;&emsp;• 键较短<br>
&emsp;&emsp;• 字母表较小<br>
&emsp;&emsp;• 内存充足<br>
&emsp;&emsp;• 需要前缀 / 通配符操作<br>
不适合<br>
&emsp;&emsp;• 大字母表<br>
&emsp;&emsp;• 长字符串<br>
&emsp;&emsp;• 内存受限<br>

- 七、三向单词查找树（TST）为什么出现？<br>
一句话动机：用“时间换空间”，解决 Trie 的内存爆炸问题<br>
1.TST 的核心变化<br>
Trie：<br>
&emsp;&emsp;• 一个结点 = R 条链接<br>
TST：<br>
&emsp;&emsp;• 一个结点：<br>
&emsp;&emsp;&emsp;&emsp;◦ 1 个字符<br>
&emsp;&emsp;&emsp;&emsp;◦ 3 条链接<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 左：小于<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 中：等于<br>
&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;▪ 右：大于<br>
本质：把“R 向数组”变成“按字符比较的 BST”<br>

2.TST 和 Trie 的关系（非常重要）<br>

|Trie            |            TST               |
|----------------|------------------------------|
|R 向分支         |           3 向分支            |
|快              |           稍慢                |
|占内存大         |           非常省内存           |
|与插入顺序无关    |           受插入顺序影响        |

3.例子：我们假设当前要处理的字符是 c，而当前结点存储的字符是 m<br>
那么需要比较：c 和 m<br>
有三种可能：<br>
情况一：c 小于 m<br>
c < m<br>
往左边走：<br>

```text
       m
      /
   left
```

<br>

情况二：c 等于 m<br>
c == m<br>
往中间走：<br>

```text
       m
        |
       mid

```
<br>
同时，注意这时要处理字符串的下一个字符。<br>

情况三：c 大于 m<br>
c > m<br>
往右边走：<br>

```text
       m
        \
        right

```

<br>
因此：<br>
&emsp;&emsp;- 左右链接负责比较当前字符。<br>
&emsp;&emsp;- 中间链接负责进入下一个字符的位置。<br>
这是理解 TST 最重要的地方。<br>

- 八、TST 的性能结论<br>
1.时间<br>
&emsp;&emsp;• 命中查找：<br>
&emsp;&emsp;&emsp;&emsp;◦ 每个字符 ≈ 常数次比较<br>
&emsp;&emsp;• 未命中查找：<br>
&emsp;&emsp;&emsp;&emsp;◦ 平均 ≈ ln N 次字符比较<br>
仍然远好于“整串比较”<br>

2.空间<br>
&emsp;&emsp;• 每个结点只 3 个指针<br>
&emsp;&emsp;• 对大字母表（Unicode）非常友好<br>
这使 TST 成为现实工程中的首选<br>

- 九、Trie / TST 与字符串排序的深层关系<br>
书里反复强调一个思想：字符串排序算法<->字符串查找树<br>
对应关系：<br>

|排序算法                |            查找结构              |
|-----------------------|--------------------------------|
|高位优先字符串排序        |            R向Trie              |
|三向字符串快速排序        |            TST                  |

排序的递归结构 = 查找树的形状<br>
这是算法设计里非常漂亮的“对偶关系”。<br>

- 十、最终：到底该用哪种？<br>
书最后给的工程级结论<br>
R 向 Trie<br>
&emsp;&emsp;• 最快<br>
&emsp;&emsp;• 内存巨大<br>
&emsp;&emsp;• 适合：<br>
&emsp;&emsp;&emsp;&emsp;◦ 小字母表<br>
&emsp;&emsp;&emsp;&emsp;◦ 短字符串<br>
&emsp;&emsp;&emsp;&emsp;◦ 内存不敏感<br>

三向Trie（TST）<br>
&emsp;&emsp;• 稍慢<br>
&emsp;&emsp;• 内存友好<br>
&emsp;&emsp;• 最通用、最稳妥<br>
&emsp;&emsp;• 适合：<br>
&emsp;&emsp;&emsp;&emsp;◦ Unicode<br>
&emsp;&emsp;&emsp;&emsp;◦ 非随机键<br>
&emsp;&emsp;&emsp;&emsp;◦ 真实世界数据<br>

Hash<br>
&emsp;&emsp;• 快<br>
&emsp;&emsp;• 但：<br>
&emsp;&emsp;&emsp;&emsp;◦ 不支持有序操作<br>
&emsp;&emsp;&emsp;&emsp;◦ 不支持前缀 / 通配符<br>

- 十一、一句话总结<br>
Trie 和 TST 是“为字符串量身定做的符号表”，它们用“字符路径”代替“字符串比较”，以空间换时间（Trie），或用时间换空间（TST），是现代文本、搜索和信息检索系统的核心数据结构。<br>
