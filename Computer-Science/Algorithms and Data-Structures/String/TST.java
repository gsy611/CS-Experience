class TST {
    private static class Node {
        char c;
        Node left, mid, right;
        boolean isEnd;
        Node(char c) {
            this.c = c;
        }
    }
    private Node root;
    public void insert(String word) {
        root = insert(root, word, 0);
    }
    private Node insert(Node node, String word, int index) {
        char c = word.charAt(index);
        if (node == null) {
            node = new Node(c);
        }
        if (c < node.c) {
            node.left = insert(node.left, word, index);
        }
        else if (c > node.c) {
            node.right = insert(node.right, word, index);
        }
        else if (index < word.length() - 1) {
            node.mid = insert(node.mid, word, index + 1);
        }
        else {
            node.isEnd = true;
        }
        return node;
    }
    public static void main(String[] args) {
        TST tst = new TST();
        String[] words = {
            "no", "is", "th", "ti",
            "fo", "al", "go", "pe",
            "to", "co", "to", "th",
            "ai", "of", "th", "pao"
        };
        for (String word : words) {
            tst.insert(word);
        }
    }
}
