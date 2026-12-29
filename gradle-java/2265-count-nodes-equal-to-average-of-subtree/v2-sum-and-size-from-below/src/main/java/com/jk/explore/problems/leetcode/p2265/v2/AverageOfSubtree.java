package com.jk.explore.problems.leetcode.p2265.v2;

import java.util.*;

public class AverageOfSubtree {

    private int count;

    public int averageOfSubtree(TreeNode root) {
        count = 0;
        sumAndSize(root);
        return count;
    }

    private int[] sumAndSize(TreeNode node) {
        if (node == null) return new int[]{0, 0};
        int[] l = sumAndSize(node.left), r = sumAndSize(node.right);
        int sum = l[0] + r[0] + node.val, size = l[1] + r[1] + 1;
        if (node.val == sum / size) count++;
        return new int[]{sum, size};
    }
}
