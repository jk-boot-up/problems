package com.jk.explore.problems.leetcode.p2096.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class TreeDirections {

    public String getDirections(TreeNode root, int startValue, int destValue) {
        MyHashMap<TreeNode, TreeNode> parent = new MyHashMap<>();
        TreeNode start = link(root, null, parent, startValue);
        MyHashMap<TreeNode, TreeNode> from = new MyHashMap<>();
        MyHashMap<TreeNode, Character> letter = new MyHashMap<>();
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(start));
        from.put(start, start);
        while (true) {
            TreeNode n = queue.poll();
            if (n.val == destValue) {
                StringBuilder way = new StringBuilder();
                for (; n != start; n = from.get(n)) way.append(letter.get(n));
                return way.reverse().toString();
            }
            TreeNode[] next = {n.left, n.right, parent.get(n)};
            for (int i = 0; i < 3; i++) {
                if (next[i] == null || from.containsKey(next[i])) continue;
                from.put(next[i], n);
                letter.put(next[i], "LRU".charAt(i));
                queue.add(next[i]);
            }
        }
    }

    private TreeNode link(TreeNode node, TreeNode up, MyHashMap<TreeNode, TreeNode> parent, int value) {
        if (node == null) return null;
        parent.put(node, up);
        TreeNode l = link(node.left, node, parent, value), r = link(node.right, node, parent, value);
        return node.val == value ? node : l != null ? l : r;
    }
}
