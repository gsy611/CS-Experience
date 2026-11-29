public class BST<Key extends Comparable<Key>, Value>{//<Key,Value>:这里使用java generics,意味着这个BST可以存储不同类型的数据
private Node root; 
private class Node {
    private Key key;
    private Value val;
    private Node left, right;
    private int N; 
    public Node(Key key, Value val, int N) {
            this.key = key;
            this.val = val;
            this.N = N;
        }
    }
public Value get(Key key){//提供给外部使用
    return get(root, key); 
}
private Value get(Node x, Key key)//真正负责递归查找
{ //在以x为根结点的子树中查找并返回key所对应的值；
//如果找不到则返回nul 
if (x == null) return null;
int cmp = key.compareTo(x.key);
if      (cmp < 0) return get(x.left, key);
else if (cmp > 0) return get(x.right, key);
else              return x.val;
}
public void put(Key key, Value val) {
    root = put(root, key, val);
}
private Node put(Node x,Key key, Value val){ //查找key,找到则更新它的值，否则为它创建一个新的结点
//如果key存在于以x为根结点的子树中则更新它的值；
//否则将以key和val为键值对的新结点插入到该子树中
if (x == null) return new Node(key, val,1);
int cmp = key.compareTo(x.key);
if      (cmp < 0) x.left = put(x.left, key, val);
else if (cmp > 0) x.right = put(x.right, key, val);
else    x.val = val;
x.N = size(x.left) + size(x.right) + 1;
return x;
}
// ======== 辅助方法 ========

    // 返回节点 x 的子树大小
    private int size(Node x) {
        if (x == null) return 0;
        return x.N;
    }

    // 返回整棵树大小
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
        sb.append(x.key).append(" "); // 用空格分隔
        inorder(x.right, sb);
    }
}