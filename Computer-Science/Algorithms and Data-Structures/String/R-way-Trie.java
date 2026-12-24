class Trie {
    private static final int R = 26;

    private static class Node {
        Node[] next = new Node[R];
        boolean isEnd = false;
    }
    private Node root = new Node();
    public void insert(String word) {
        Node current = root;
        for (int i = 0; i < word.length(); i++) {
            char c = word.charAt(i);
            int index = c - 'a';
            // 如果对应的子节点不存在，就创建
            if (current.next[index] == null) {
                current.next[index] = new Node();
            }
            current = current.next[index];
        }
        // 标记单词结束
        current.isEnd = true;
    }

    public static void main(String[] args) {
        Trie trie = new Trie();
        String[] words = {
            "no", "is", "th", "ti",
            "fo", "al", "go", "pe",
            "to", "co", "to", "th",
            "ai", "of", "th", "pao"
        };
        for (String word : words) {
            trie.insert(word);
        }
    }
}

