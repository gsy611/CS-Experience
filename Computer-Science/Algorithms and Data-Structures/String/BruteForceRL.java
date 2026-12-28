public class BruteForceRL {

    // 查找第一次出现的位置
    public static int search(String pat, String txt) {

        int M = pat.length();
        int N = txt.length();

        for (int i = 0; i <= N - M; i++) {

            int j;

            // 从右向左匹配
            for (j = M - 1; j >= 0; j--) {

                if (pat.charAt(j) != txt.charAt(i + j)) {
                    break;
                }
            }

            if (j < 0) {
                return i;
            }
        }

        return N;
    }

    // 统计模式字符串出现的次数
    public static int count(String pat, String txt) {

        int M = pat.length();
        int N = txt.length();

        int count = 0;

        for (int i = 0; i <= N - M; i++) {

            int j;

            // 从右向左匹配
            for (j = M - 1; j >= 0; j--) {

                if (pat.charAt(j) != txt.charAt(i + j)) {
                    break;
                }
            }

            // 完全匹配
            if (j < 0) {
                count++;
            }
        }

        return count;
    }

    // 打印所有出现的位置
    public static void searchAll(String pat, String txt) {

        int M = pat.length();
        int N = txt.length();

        for (int i = 0; i <= N - M; i++) {

            int j;

            // 从右向左匹配
            for (j = M - 1; j >= 0; j--) {

                if (pat.charAt(j) != txt.charAt(i + j)) {
                    break;
                }
            }

            // 完全匹配
            if (j < 0) {
                System.out.println(i);
            }
        }
    }

    public static void main(String[] args) {

        String txt = "AAAAA";
        String pat = "AAA";

        System.out.println("Count: " + count(pat, txt));

        System.out.println("All positions:");
        searchAll(pat, txt);
    }
}
