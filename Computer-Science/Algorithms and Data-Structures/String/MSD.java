public class MSD {
    private static final int R = 256;  // 字母表大小（扩展ASCII）
    private static final int M = 15;   // 小数组阈值，用插入排序
    private static String[] aux;       // 辅助数组
    // 返回字符串 s 第 d 个字符的 ASCII 值，若超出长度返回 -1
    private static int charAt(String s, int d) {
        if (d < s.length()) return s.charAt(d);
        else return -1;
    }
    // 公共接口
    public static void sort(String[] a) {
        int N = a.length;
        aux = new String[N];
        sort(a, 0, N - 1, 0);
    }
    // 对 a[lo..hi] 按第 d 个字符进行 MSD 排序
    private static void sort(String[] a, int lo, int hi, int d) {
        if (hi <= lo + M) {
            insertion(a, lo, hi, d); // 小数组使用插入排序
            return;
        }
        int[] count = new int[R + 2]; // 频率数组
        // 1. 统计频率
        for (int i = lo; i <= hi; i++) {
            int c = charAt(a[i], d) + 2; // +2 是为了处理 -1
            count[c]++;
        }
        // 2. 转换为索引
        for (int r = 0; r < R + 1; r++) {
            count[r + 1] += count[r];
        }
        // 3. 数据分类
        for (int i = lo; i <= hi; i++) {
            int c = charAt(a[i], d) + 1;
            aux[count[c]++] = a[i];
        }
        // 4. 回写
        for (int i = lo; i <= hi; i++) {
            a[i] = aux[i - lo];
        }
        // 5. 递归，对每个子数组继续按下一字符排序
        for (int r = 0; r < R; r++) {
            sort(a, lo + count[r], lo + count[r + 1] - 1, d + 1);
        }
    }
    // 插入排序，用于小数组
    private static void insertion(String[] a, int lo, int hi, int d) {
        for (int i = lo; i <= hi; i++) {
            for (int j = i; j > lo && less(a[j], a[j - 1], d); j--) {
                String temp = a[j];
                a[j] = a[j - 1];
                a[j - 1] = temp;
            }
        }
    }
    // 比较两个字符串，从第 d 个字符开始
    private static boolean less(String v, String w, int d) {
        return v.substring(d).compareTo(w.substring(d)) < 0;
    }
    // 测试
    public static void main(String[] args) {
        String[] arr = {
            "she", "sells", "seashells", "by",
            "the", "seashore", "the", "shells",
            "she", "are", "surely"
        };
        sort(arr);
        for (String s : arr) {
            System.out.println(s);
        }
    }
}
 