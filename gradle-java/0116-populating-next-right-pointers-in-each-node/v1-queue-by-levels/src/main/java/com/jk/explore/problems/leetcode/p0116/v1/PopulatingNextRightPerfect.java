package com.jk.explore.problems.leetcode.p0116.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class PopulatingNextRightPerfect {

    public static class Node {
        public int val;
        public Node left, right, next;

        public Node(int val, Node left, Node right) {
            this.val = val;
            this.left = left;
            this.right = right;
        }
    }

    public Node connect(Node root) {
        if (root == null) return null;
        Deque<Node> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            for (int left = queue.size(); left > 0; left--) {
                Node node = queue.poll();
                if (left > 1) node.next = queue.peek();
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return root;
    }
}
