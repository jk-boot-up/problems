package com.jk.explore.problems.leetcode.p0653.v1;

import java.util.*;

public class TwoSumIV {

    public boolean findTarget(TreeNode root, int k) {
        return visit(root, root, k);
    }

    private boolean visit(TreeNode node, TreeNode root, int k) {
        if (node == null) return false;
        int wanted = k - node.val;
        TreeNode partner = root;
        while (partner != null && partner.val != wanted) partner = wanted < partner.val ? partner.left : partner.right;
        return partner != null && partner != node || visit(node.left, root, k) || visit(node.right, root, k);
    }
}
