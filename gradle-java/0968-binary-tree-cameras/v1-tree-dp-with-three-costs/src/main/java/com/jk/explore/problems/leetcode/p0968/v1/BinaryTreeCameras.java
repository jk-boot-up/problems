package com.jk.explore.problems.leetcode.p0968.v1;

import java.util.*;

public class BinaryTreeCameras {

    private static final int INF = 1_000_000;

    public int minCameraCover(TreeNode root) {
        int[] r = solve(root);
        return Math.min(r[0], r[1]);
    }

    /** Returns {camera here, covered by a child, not covered yet}. */
    private int[] solve(TreeNode node) {
        if (node == null) return new int[]{INF, 0, 0};
        int[] l = solve(node.left), r = solve(node.right);
        int leftSafe = Math.min(l[0], l[1]), rightSafe = Math.min(r[0], r[1]);
        int camera = 1 + Math.min(leftSafe, l[2]) + Math.min(rightSafe, r[2]);
        int covered = Math.min(l[0] + rightSafe, r[0] + leftSafe);
        return new int[]{Math.min(camera, INF), Math.min(covered, INF), l[1] + r[1]};
    }
}
