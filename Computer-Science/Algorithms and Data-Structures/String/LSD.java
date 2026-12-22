public class LSD {
    // LSD排序只适合定长字符串
    public static void sort(String[] a, int W) {
        int N = a.length;       // 数组长度
        int R = 256;            // 字母表大小（扩展ASCII）
        String[] aux = new String[N]; // 辅助数组
        // 从右到左依次处理每一列字符
        for (int d = W - 1; d >= 0; d--) {//d 表示当前正在处理字符串的第几个字符
            int[] count = new int[R + 1]; // 频率统计数组，长度 R+1，我们需要多一个位置，方便把频率转换成起始索引
            // 1. 统计每个字符出现的频率
            for (int i = 0; i < N; i++) {
                count[a[i].charAt(d) + 1]++;//获取第 i 个字符串的第 d 个字符
            }
            // 2. 将频率转换为起始索引
            for (int r = 0; r < R; r++) {
                count[r + 1] += count[r];
            }
            // 3. 数据分类，将元素移动到辅助数组
            for (int i = 0; i < N; i++) {
                aux[count[a[i].charAt(d)]++] = a[i];
            }
            // 4. 回写到原数组
            for (int i = 0; i < N; i++) {
                a[i] = aux[i];
            }
        }
    }
    // 测试
    public static void main(String[] args) {
        String[] arr = {
            "4PGC938", "1ICK750", "3CI0720", "1OHV845",
            "2RLA629", "3ATW723", "2IYE230", "4JZY524"
        };
        int W = 7; // 所有字符串长度相同
        sort(arr, W);
        // 输出排序结果
        for (String s : arr) {
            System.out.println(s);
        }
    }
}
