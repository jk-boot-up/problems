package com.jk.explore.problems.leetcode.p0297.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.LinkedList;
import java.util.StringJoiner;

public class Codec {

    public String serialize(TreeNode root) {
        StringJoiner out = new StringJoiner(",");
        LinkedList<TreeNode> stack = new LinkedList<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node == null ? "#" : String.valueOf(node.val));
            if (node == null) continue;
            stack.push(node.right);
            stack.push(node.left);
        }
        return out.toString();
    }

    public TreeNode deserialize(String data) {
        String[] tokens = data.split(",");
        TreeNode root = node(tokens[0]);
        Deque<TreeNode> open = new ArrayDeque<>();
        if (root != null) open.push(root);
        boolean left = true;
        for (int i = 1; i < tokens.length; i++) {
            TreeNode node = node(tokens[i]);
            if (left) open.peek().left = node;
            else open.pop().right = node;
            if (node != null) open.push(node);
            left = node != null;
        }
        return root;
    }

    private TreeNode node(String token) {
        return token.equals("#") ? null : new TreeNode(Integer.parseInt(token));
    }
}
