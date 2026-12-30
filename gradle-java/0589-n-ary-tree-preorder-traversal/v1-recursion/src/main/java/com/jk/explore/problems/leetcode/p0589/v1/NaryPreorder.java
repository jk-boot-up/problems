package com.jk.explore.problems.leetcode.p0589.v1;

import java.util.ArrayList;
import java.util.List;

public class NaryPreorder {

    public static final class Node {
        public int val;
        public List<Node> children;

        public Node(int val, Node... children) {
            this.val = val;
            this.children = new ArrayList<>(List.of(children));
        }
    }

    public List<Integer> preorder(Node root) {
        List<Integer> out = new ArrayList<>();
        if (root != null) visit(root, out);
        return out;
    }

    private void visit(Node node, List<Integer> out) {
        out.add(node.val);
        for (Node child : node.children) visit(child, out);
    }
}
