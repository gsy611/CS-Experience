
public class BoyerMoore {

    private final int R = 256;
    private final String pat;
    private final int[] right;

    // 构造方法
    public BoyerMoore(String pat) {
        this.pat = pat;

        right = new int[R];

        // 初始化为 -1，表示字符没有出现在模式串中
        for (int c = 0; c < R; c++) {
            right[c] = -1;
        }

        // 记录每个字符在模式串中最右边出现的位置
        for (int j = 0; j < pat.length(); j++) {
            right[pat.charAt(j)] = j;
        }
    }

    // 查找第一次出现的位置
    public int search(String txt) {
        int M = pat.length();
        int N = txt.length();

        int skip;

        for (int i = 0; i <= N - M; i += skip) {
            skip = 0;

            for (int j = M - 1; j >= 0; j--) {
                if (pat.charAt(j) != txt.charAt(i + j)) {
                    skip = Math.max(1, j - right[txt.charAt(i + j)]);
                    break;
                }
            }

            if (skip == 0) {
                return i;
            }
        }

        return N;
    }

    // 统计出现次数
    public int count(String txt) {
        int M = pat.length();
        int N = txt.length();

        int count = 0;

        // 检查所有可能的起始位置
        for (int i = 0; i <= N - M; ) {
            int skip = 0;

            for (int j = M - 1; j >= 0; j--) {
                if (pat.charAt(j) != txt.charAt(i + j)) {
                    skip = Math.max(
                        1,
                        j - right[txt.charAt(i + j)]
                    );
                    break;
                }
            }

            if (skip == 0) {
                count++;

                // 匹配成功后移动 1 位，保留重叠匹配
                i++;
            } else {
                i += skip;
            }
        }

        return count;
    }

    // 打印所有出现的位置
    public void searchAll(String txt) {
        int M = pat.length();
        int N = txt.length();

        for (int i = 0; i <= N - M; ) {
            int skip = 0;

            for (int j = M - 1; j >= 0; j--) {
                if (pat.charAt(j) != txt.charAt(i + j)) {
                    skip = Math.max(
                        1,
                        j - right[txt.charAt(i + j)]
                    );
                    break;
                }
            }

            if (skip == 0) {
                System.out.println(i);

                // 继续检查下一个位置
                i++;
            } else {
                i += skip;
            }
        }
    }

    public static void main(String[] args) {
        String pat = "ABC";
        String txt = "ABCABCABC";

        BoyerMoore bm = new BoyerMoore(pat);

        System.out.println("Count: " + bm.count(txt));

        System.out.println("All positions:");
        bm.searchAll(txt);
    }
}
