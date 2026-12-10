public class LeftLeaningRedBlackBST<Key extends Comparable<Key>,Value> {
    private static final boolean RED=true;//final:定义后不能再修改了
    private static final boolean BLACK=false;
    private Node root;
    private class Node{//定义Node内部类
        Key key;
        Value val;
        Node left,right;
        boolean color;//表示当前节点与父节点之间链接的颜色
        int N;//以当前节点为根的子树节点总数
        Node(Key key,Value val,int N,boolean color){//Node构造方法
            this.key=key;
            this.val=val;
            this.N=N;
            this.color=color;
        }
    }
    //判断节点 h 对应的链接是否为红色。
    private boolean isRed(Node h){
        if(h==null)return false;
        return h.color==RED;
    }
    private Node rotateLeft(Node h){
        Node x=h.right;
        h.right=x.left;
        x.left=h;
        x.color=h.color;//让新根节点继承原来h的颜色
        h.color=RED;
        x.N=h.N;
        h.N=size(h.left)+size(h.right)+1;
        return x;
    }
    private Node rotateRight(Node h){
        Node x = h.left;
        h.left = x.right;
        x.right = h;
        x.color = h.color;
        h.color = RED;
        x.N = h.N;
        h.N = size(h.left) + size(h.right) + 1;
        return x;
    }
    private void flipColors(Node h){//改变父节点和两个子节点之间链接的颜色
        h.color=!h.color;
        h.left.color=!h.left.color;
        h.right.color=!h.right.color;
    }
    private int size(Node x){
        if(x==null)return 0;
        return x.N;
    }
    public int size(){
        return size(root);
    }
    public void put(Key key,Value val){
        if (key==null){
            throw new IllegalArgumentException("Key cannot be null");
        }
        root=put(root,key,val);
        root.color=BLACK;//将根节点设置为black
    }
    private Node put(Node h,Key key,Value val){
        if (h==null)
            return new Node(key,val,1,RED);
        int cmp=key.compareTo(h.key);
        if (cmp < 0) h.left = put(h.left, key, val);
        else if (cmp > 0) h.right = put(h.right, key, val);
        else h.val = val;
        // 1. 右红左黑：左旋转
        if(isRed(h.right)&&!isRed(h.left)) h=rotateLeft(h);
        // 2. 连续两个左红：右旋转
        if (isRed(h.left) && isRed(h.left.left)) h = rotateRight(h);
        // 3. 左右链接都是红色：颜色翻转
        if (isRed(h.left) && isRed(h.right)) flipColors(h);
        h.N=size(h.left)+size(h.right)+1;
        return h;
    }
    // ==================== 查找 Key 对应的 Value ====================
    public Value get(Key key) {
        if (key == null) {
            throw new IllegalArgumentException("Key cannot be null");
        }
        Node x = root;
        while (x != null) {
            int cmp = key.compareTo(x.key);
            if (cmp < 0) {
                x = x.left;
            }
            else if (cmp > 0) {
                x = x.right;
            }
            else {
                return x.val;
            }
        }
        return null;
    }
    // ==================== 中序遍历 ====================
    public void printInOrder() {
        printInOrder(root);
        System.out.println();
    }
    private void printInOrder(Node x) {
        if (x == null) return;

        printInOrder(x.left);
        System.out.print(x.key + ":" + x.val + " ");
        printInOrder(x.right);
    }
    // ==================== Main 测试程序 ====================
    public static void main(String[] args) {

        LeftLeaningRedBlackBST<Integer, String> tree = new LeftLeaningRedBlackBST<>();

        // 插入数据
        tree.put(10, "Apple");
        tree.put(20, "Banana");
        tree.put(30, "Orange");
        tree.put(15, "Grape");
        tree.put(5, "Mango");
        tree.put(25, "Peach");

        // 输出中序遍历
        System.out.println("In-order traversal:");
        tree.printInOrder();

        // 输出节点数量
        System.out.println("Tree size: " + tree.size());

        // 查找
        System.out.println("Get key 20: " + tree.get(20));
        System.out.println("Get key 15: " + tree.get(15));

        // 查找不存在的 Key
        System.out.println("Get key 100: " + tree.get(100));

        // 更新已有 Key
        tree.put(20, "Watermelon");
        System.out.println("After updating key 20:");
        System.out.println("Get key 20: " + tree.get(20));
        System.out.println("Tree size: " + tree.size());
    }

}
