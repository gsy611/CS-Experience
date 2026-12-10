//二叉树的节点有左右子节点，而不像数组可以按下标直接访问。所以如果你想访问或处理树上的每个节点，需要一种遍历顺序。
public class BSTChars{
    static class Node{
        char key;
        Node left,right;//指向左子节点和右子节点（BST 的标准结构）。
        Node(char k){//构造函数，初始化节点的键并把左右子节点设为 null,负责创建新节点
            key =k;left=right=null;
        }
    }
//insert() 主要负责插入节点，而 put() 主要负责插入或更新键值对（Key-Value Pair）。
    public static Node insert(Node root,char k){//把键k插入以 root 为根的BST，返回（可能更新后的）根节点。
        if(root==null)return new Node(k);
        if(k==root.key){
            return root;
        }else if(k<root.key){
            root.left=insert(root.left,k);
        }else{
            root.right=insert(root.right,k);
        }
        return root;
    }
    public static void inorder(Node root,StringBuilder sb){//中序遍历先左子树，再访问根，再右子树
        //StringBuilder是Java 中一个用来高效构建字符串的类，用于累积访问到的节点键（比用 String 连接更高效）。
        if (root==null)return;
        inorder(root.left,sb);
        sb.append(root.key);//sb.append(x) 把 x 的内容加到sb现有内容的末尾。
        inorder(root.right,sb);
    }
    public static void preorder(Node root,StringBuilder sb){//先序遍历先访问根，再左，再右。
        if(root==null)return;
        sb.append(root.key);
        preorder(root.left,sb);
        preorder(root.right,sb);
    
    }
    public static void postorder(Node root, StringBuilder sb) {//后序遍历左 → 右 → 根
        if (root == null) return;
        postorder(root.left, sb);
        postorder(root.right, sb);
        sb.append(root.key);
        }
    public static void printSideways(Node root){
        printSideways(root,0);
    }
    public static void printSideways(Node node,int level){//printSideways 是为了在控制台直观显示二叉树的结构，方便理解树的形状
        if(node==null)return;
        printSideways(node.right,level+1);//先打印右子树，层级加 1
        for(int i=0;i<level;i++)System.out.print("");//根据层级打印缩进（4 个空格）以显示层次。
            System.out.println(node.key);//打印当前节点键并换行。
            printSideways(node.left,level+1); //最后打印左子树。 
    }
    public static void main(String[] args) {
        String raw = "EASYQUESTIO N"; // 原始输入（含空格）
        String s = raw.replace(" ", ""); // 去掉空格 -> "EASYQUESTION"
        Node root = null;
        System.out.println("insertion order: " + s);
        for (char c : s.toCharArray()) {
            root = insert(root, c);
        }
        StringBuilder sb= new StringBuilder();
        preorder(root, sb);
        System.out.println("preorder:" + sb.toString());
        sb = new StringBuilder();
        inorder(root, sb);
        System.out.println("inorder:" + sb.toString());
        sb = new StringBuilder();
        postorder(root, sb);
        System.out.println("postorder:" + sb.toString());
        System.out.println("Lateral representation of a tree (right subtree on top, left subtree on the bottom))：");
        printSideways(root);
    }
}

    
