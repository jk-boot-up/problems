package com.jk.explore.problems.leetcode.p0968.v2;

import java.util.*;

public class BinaryTreeCameras {

    private static final int UNCOVERED = 0, CAMERA = 1, COVERED = 2;
    private int cameras;

    public int minCameraCover(TreeNode root) {
        cameras = 0;
        if (state(root) == UNCOVERED) cameras++;
        return cameras;
    }

    private int state(TreeNode node) {
        if (node == null) return COVERED;
        int left = state(node.left), right = state(node.right);
        if (left == UNCOVERED || right == UNCOVERED) {
            cameras++;
            return CAMERA;
        }
        return left == CAMERA || right == CAMERA ? COVERED : UNCOVERED;
    }
}
