package com.jk.explore.problems.leetcode.p0654.v1;

import java.util.*;

public class MaximumBinaryTree {

    public TreeNode constructMaximumBinaryTree(int[] nums) {
        return build(nums, 0, nums.length);
    }

    private TreeNode build(int[] nums, int from, int to) {
        if (from == to) return null;
        int top = from;
        for (int i = from; i < to; i++) if (nums[i] > nums[top]) top = i;
        TreeNode node = new TreeNode(nums[top]);
        node.left = build(nums, from, top);
        node.right = build(nums, top + 1, to);
        return node;
    }
}
