public class RabinKarp {

    private final String pat;
    private final int M;
    private final long patHash;

    private final int R = 256;
    private final long Q = 997;

    private long RM;

    // 构造方法
    public RabinKarp(String pat) {
        this.pat = pat;
        this.M = pat.length();

        // 计算 R^(M-1) % Q
        RM = 1;

        for (int i = 1; i < M; i++) {
            RM = (R * RM) % Q;
        }

        // 计算模式串哈希值
        patHash = hash(pat, M);
    }

    // 计算字符串哈希值
    private long hash(String key, int M) {
        long h = 0;

        for (int j = 0; j < M; j++) {
            h = (R * h + key.charAt(j)) % Q;
        }

        return h;
    }

    // 判断哈希值相同后，逐字符验证
    private boolean check(String txt, int i) {
        for (int j = 0; j < M; j++) {
            if (pat.charAt(j) != txt.charAt(i + j)) {
                return false;
            }
        }

        return true;
    }

    // 计算指定窗口的哈希值
    private long nextHash(long txtHash, char oldChar, char newChar) {
        txtHash = (txtHash - (oldChar * RM) % Q + Q) % Q;
        txtHash = (txtHash * R + newChar) % Q;

        return txtHash;
    }

    // 查找第一次出现的位置
    public int search(String txt) {
        int N = txt.length();

        if (N < M) {
            return N;
        }

        long txtHash = hash(txt, M);

        if (patHash == txtHash && check(txt, 0)) {
            return 0;
        }

        for (int i = M; i < N; i++) {
            txtHash = nextHash(
                txtHash,
                txt.charAt(i - M),
                txt.charAt(i)
            );

            int offset = i - M + 1;

            if (patHash == txtHash && check(txt, offset)) {
                return offset;
            }
        }

        return N;
    }

    // 统计出现次数
    public int count(String txt) {
        int N = txt.length();

        if (N < M) {
            return 0;
        }

        int count = 0;
        long txtHash = hash(txt, M);

        // 检查第一个窗口
        if (patHash == txtHash && check(txt, 0)) {
            count++;
        }

        // 检查剩余窗口
        for (int i = M; i < N; i++) {
            txtHash = nextHash(
                txtHash,
                txt.charAt(i - M),
                txt.charAt(i)
            );

            int offset = i - M + 1;

            if (patHash == txtHash && check(txt, offset)) {
                count++;
            }
        }

        return count;
    }

    // 打印所有出现的位置
    public void searchAll(String txt) {
        int N = txt.length();

        if (N < M) {
            return;
        }

        long txtHash = hash(txt, M);

        // 检查第一个窗口
        if (patHash == txtHash && check(txt, 0)) {
            System.out.println(0);
        }

        // 检查剩余窗口
        for (int i = M; i < N; i++) {
            txtHash = nextHash(
                txtHash,
                txt.charAt(i - M),
                txt.charAt(i)
            );

            int offset = i - M + 1;

            if (patHash == txtHash && check(txt, offset)) {
                System.out.println(offset);
            }
        }
    }

    public static void main(String[] args) {
        String pat = "ABC";
        String txt = "ABCABCABC";

        RabinKarp rk = new RabinKarp(pat);

        System.out.println("Count: " + rk.count(txt));

        System.out.println("All positions:");
        rk.searchAll(txt);
    }
}
