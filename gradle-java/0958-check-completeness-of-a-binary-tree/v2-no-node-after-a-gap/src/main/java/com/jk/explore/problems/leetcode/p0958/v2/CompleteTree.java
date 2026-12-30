package com.jk.explore.problems.leetcode.p0958.v2;

import java.util.LinkedList;
import java.util.Queue;

public class CompleteTree {

    public boolean isCompleteTree(TreeNode root) {
        Queue<TreeNode> queue = new LinkedList<>(); // allows null
        queue.add(root);
        while (queue.peek() != null) {
            TreeNode node = queue.poll();
            queue.add(node.left);
            queue.add(node.right);
        }
        for (TreeNode node : queue) if (node != null) return false;
        return true;
    }
}
