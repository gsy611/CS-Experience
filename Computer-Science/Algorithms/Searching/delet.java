public class delet<Key extends Comparable<Key>, Value> {
    private Node root; // 根节点
    private class Node {
        private Key key;
        private Value val;
        private Node left, right;
        private int N; // 以该节点为根的子树节点数
        public Node(Key key, Value val, int N) {
            this.key = key;
            this.val = val;
            this.N = N;
        }
    }
    // ======== 删除最小节点 ========
    public void deleteMin() {
        if (root != null) {
            root = deleteMin(root);
        }
    }
    private Node deleteMin(Node x) {
        if (x.left == null) return x.right; // 左子树为空，当前节点就是最小节点，返回右子树
        x.left = deleteMin(x.left);        // 递归删除左子树的最小节点
        x.N = size(x.left) + size(x.right) + 1; // 更新节点数量
        return x;
    }
    // ======== 删除指定节点 ========
    public void delete(Key key) {
        root = delete(root, key);
    }
    private Node delete(Node x, Key key) {
        if (x == null) return null; // 没找到，直接返回 null
        int cmp = key.compareTo(x.key);
        if (cmp < 0) x.left = delete(x.left, key);   // 去左子树删除
        else if (cmp > 0) x.right = delete(x.right, key); // 去右子树删除
        else {
            // 找到节点 x，要删除它
            if (x.right == null) return x.left; // 只有左子树或没有子树
            if (x.left == null) return x.right; // 只有右子树
            // 两个子树都有节点
            Node t = x;                // 保存当前节点
            x = min(t.right);           // 找右子树最小节点作为新的根
            x.right = deleteMin(t.right); // 删除右子树的最小节点
            x.left = t.left;             // 左子树接上
        }
        // 更新节点数量
        x.N = size(x.left) + size(x.right) + 1;
        return x;
    }
    // ======== 查找最小节点 ========
    public Key min() {
        if (root == null) return null;
        return min(root).key;
    }
    private Node min(Node x) {
        if (x.left == null) return x; // 左子树为空，当前节点最小
        return min(x.left);           // 递归寻找最左节点
    }
    // ======== 辅助方法 ========
    private int size(Node x) {
        if (x == null) return 0;
        return x.N;
    }
    public int size() {
        return size(root);
    }
    // ======== 中序遍历打印 ========
    public void inorderPrint() {
        StringBuilder sb = new StringBuilder();
        inorder(root, sb);
        System.out.println(sb.toString());
    }
    private void inorder(Node x, StringBuilder sb) {
        if (x == null) return;
        inorder(x.left, sb);
        sb.append(x.key).append(" ");
        inorder(x.right, sb);
    }
    // ======== 插入与查找（可选） ========
    public void put(Key key, Value val) {
        root = put(root, key, val);
    }
    private Node put(Node x, Key key, Value val) {
        if (x == null) return new Node(key, val, 1);
        int cmp = key.compareTo(x.key);
        if (cmp < 0) x.left = put(x.left, key, val);
        else if (cmp > 0) x.right = put(x.right, key, val);
        else x.val = val;
        x.N = size(x.left) + size(x.right) + 1;
        return x;
    }
    public Value get(Key key) {
        return get(root, key);
    }
    private Value get(Node x, Key key) {
        if (x == null) return null;
        int cmp = key.compareTo(x.key);
        if (cmp < 0) return get(x.left, key);
        else if (cmp > 0) return get(x.right, key);
        else return x.val;
    }
}

