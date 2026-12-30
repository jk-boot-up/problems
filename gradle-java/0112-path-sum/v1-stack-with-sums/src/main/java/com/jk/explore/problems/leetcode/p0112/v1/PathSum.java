package com.jk.explore.problems.leetcode.p0112.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class PathSum {

    public boolean hasPathSum(TreeNode root, int targetSum) {
        if (root == null) return false;
        Deque<TreeNode> nodes = new ArrayDeque<>(List.of(root));
        Deque<Integer> sums = new ArrayDeque<>(List.of(root.val));
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.pop();
            int sum = sums.pop();
            if (node.left == null && node.right == null && sum == targetSum) return true;
            for (TreeNode child : new TreeNode[]{node.right, node.left}) {
                if (child == null) continue;
                nodes.push(child);
                sums.push(sum + child.val);
            }
        }
        return false;
    }
}
