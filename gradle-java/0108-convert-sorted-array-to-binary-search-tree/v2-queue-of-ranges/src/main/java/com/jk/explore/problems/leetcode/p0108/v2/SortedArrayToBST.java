package com.jk.explore.problems.leetcode.p0108.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class SortedArrayToBST {

    private record Part(TreeNode node, int from, int to) { }

    public TreeNode sortedArrayToBST(int[] nums) {
        if (nums.length == 0) return null;
        TreeNode root = new TreeNode(0);
        Deque<Part> queue = new ArrayDeque<>();
        queue.add(new Part(root, 0, nums.length - 1));
        while (!queue.isEmpty()) {
            Part part = queue.poll();
            int middle = (part.from() + part.to()) / 2;
            part.node().val = nums[middle];
            if (part.from() < middle) {
                part.node().left = new TreeNode(0);
                queue.add(new Part(part.node().left, part.from(), middle - 1));
            }
            if (middle < part.to()) {
                part.node().right = new TreeNode(0);
                queue.add(new Part(part.node().right, middle + 1, part.to()));
            }
        }
        return root;
    }
}
