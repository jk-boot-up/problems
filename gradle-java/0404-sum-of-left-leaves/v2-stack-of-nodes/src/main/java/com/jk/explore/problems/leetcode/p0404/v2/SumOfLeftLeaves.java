package com.jk.explore.problems.leetcode.p0404.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class SumOfLeftLeaves {

    public int sumOfLeftLeaves(TreeNode root) {
        int sum = 0;
        Deque<TreeNode> stack = new ArrayDeque<>(List.of(root));
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop(), left = node.left;
            if (left != null && left.left == null && left.right == null) sum += left.val;
            if (node.right != null) stack.push(node.right);
            if (left != null) stack.push(left);
        }
        return sum;
    }
}
