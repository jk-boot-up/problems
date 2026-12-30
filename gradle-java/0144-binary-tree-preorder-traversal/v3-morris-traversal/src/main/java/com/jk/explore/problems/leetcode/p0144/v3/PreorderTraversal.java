package com.jk.explore.problems.leetcode.p0144.v3;

import java.util.ArrayList;
import java.util.List;

public class PreorderTraversal {

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        TreeNode node = root;
        while (node != null) {
            if (node.left == null) {
                out.add(node.val);
                node = node.right;
                continue;
            }
            TreeNode last = node.left;
            while (last.right != null && last.right != node) last = last.right;
            if (last.right == null) {
                out.add(node.val);
                last.right = node;
                node = node.left;
            } else {
                last.right = null;
                node = node.right;
            }
        }
        return out;
    }
}
