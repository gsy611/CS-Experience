public class KMP {

    private final String pat;
    private final int[] lps;

    // 构造方法
    public KMP(String pat) {
        this.pat = pat;
        this.lps = computeLPS(pat);
    }

    // 计算 LPS 数组
    private int[] computeLPS(String pat) {
        int M = pat.length();
        int[] lps = new int[M];

        int len = 0;
        int i = 1;

        while (i < M) {
            if (pat.charAt(i) == pat.charAt(len)) {
                len++;
                lps[i] = len;
                i++;
            } else {
                if (len > 0) {
                    len = lps[len - 1];
                } else {
                    lps[i] = 0;
                    i++;
                }
            }
        }

        return lps;
    }

    // 查找第一次出现的位置
    public int search(String txt) {
        int N = txt.length();
        int M = pat.length();

        int j = 0;

        for (int i = 0; i < N; i++) {

            while (j > 0 && txt.charAt(i) != pat.charAt(j)) {
                j = lps[j - 1];
            }

            if (txt.charAt(i) == pat.charAt(j)) {
                j++;
            }

            if (j == M) {
                return i - M + 1;
            }
        }

        return N;
    }

    // 统计模式字符串出现的次数
    public int count(String txt) {
        int N = txt.length();
        int M = pat.length();

        int count = 0;
        int j = 0;

        for (int i = 0; i < N; i++) {

            while (j > 0 && txt.charAt(i) != pat.charAt(j)) {
                j = lps[j - 1];
            }

            if (txt.charAt(i) == pat.charAt(j)) {
                j++;
            }

            if (j == M) {
                count++;

                // 保留前后缀信息，继续查找重叠匹配
                j = lps[j - 1];
            }
        }

        return count;
    }

    // 打印所有出现的位置
    public void searchAll(String txt) {
        int N = txt.length();
        int M = pat.length();

        int j = 0;

        for (int i = 0; i < N; i++) {

            while (j > 0 && txt.charAt(i) != pat.charAt(j)) {
                j = lps[j - 1];
            }

            if (txt.charAt(i) == pat.charAt(j)) {
                j++;
            }

            if (j == M) {
                System.out.println(i - M + 1);

                // 继续查找重叠匹配
                j = lps[j - 1];
            }
        }
    }

    // 测试
    public static void main(String[] args) {

        String pat = "AAA";
        String txt = "AAAAA";

        KMP kmp = new KMP(pat);

        System.out.println("First position: " + kmp.search(txt));

        System.out.println("Count: " + kmp.count(txt));

        System.out.println("All positions:");
        kmp.searchAll(txt);
    }
}
