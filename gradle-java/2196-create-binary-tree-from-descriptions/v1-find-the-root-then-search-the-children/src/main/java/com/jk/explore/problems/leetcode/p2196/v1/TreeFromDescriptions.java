package com.jk.explore.problems.leetcode.p2196.v1;

import java.util.*;

public class TreeFromDescriptions {

    public TreeNode createBinaryTree(int[][] descriptions) {
        int root = descriptions[0][0];
        for (boolean moved = true; moved; ) { // go up to the root
            moved = false;
            for (int[] d : descriptions) {
                if (d[1] == root) {
                    root = d[0];
                    moved = true;
                }
            }
        }
        return build(descriptions, root);
    }

    private TreeNode build(int[][] descriptions, int value) {
        TreeNode node = new TreeNode(value);
        for (int[] d : descriptions) {
            if (d[0] != value) continue;
            if (d[2] == 1) node.left = build(descriptions, d[1]);
            else node.right = build(descriptions, d[1]);
        }
        return node;
    }
}
