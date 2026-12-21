public class Quick3String {
    // 返回字符串 s 在第 d 位的字符
    // 如果 d 超过字符串长度，返回 -1
    private static int charAt(String s, int d) {
        if (d < s.length()) return s.charAt(d);
        else return -1;
    }
    // 对整个数组排序
    public static void sort(String[] a) {
        sort(a, 0, a.length - 1, 0);
    }
    // 对 a[lo..hi] 按第 d 个字符进行三向快速排序
    private static void sort(String[] a, int lo, int hi, int d) {
        if (hi <= lo) return;
        int lt = lo, gt = hi;
        int v = charAt(a[lo], d); // 基准字符
        int i = lo + 1;
        while (i <= gt) {
            int t = charAt(a[i], d);
            if (t < v) {
                exch(a, lt++, i++);
            } else if (t > v) {
                exch(a, i, gt--);
            } else {
                i++;
            }
        }
        // 递归排序三部分
        sort(a, lo, lt - 1, d);        // 小于 v
        if (v >= 0)
            sort(a, lt, gt, d + 1);    // 等于 v（下一位字符）
        sort(a, gt + 1, hi, d);        // 大于 v
    }
    // 交换元素
    private static void exch(String[] a, int i, int j) {
        String temp = a[i];
        a[i] = a[j];
        a[j] = temp;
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
 
