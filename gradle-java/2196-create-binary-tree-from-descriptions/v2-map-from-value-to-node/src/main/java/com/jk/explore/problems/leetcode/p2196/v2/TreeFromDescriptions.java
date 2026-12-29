package com.jk.explore.problems.leetcode.p2196.v2;

import java.util.*;

public class TreeFromDescriptions {

    public TreeNode createBinaryTree(int[][] descriptions) {
        MyHashMap<Integer, TreeNode> nodes = new MyHashMap<>();
        MyHashSet<Integer> children = new MyHashSet<>();
        for (int[] d : descriptions) {
            TreeNode parent = nodes.computeIfAbsent(d[0], TreeNode::new), child = nodes.computeIfAbsent(d[1], TreeNode::new);
            if (d[2] == 1) parent.left = child;
            else parent.right = child;
            children.add(d[1]);
        }
        for (int[] d : descriptions) if (!children.contains(d[0])) return nodes.get(d[0]);
        return null;
    }
}
