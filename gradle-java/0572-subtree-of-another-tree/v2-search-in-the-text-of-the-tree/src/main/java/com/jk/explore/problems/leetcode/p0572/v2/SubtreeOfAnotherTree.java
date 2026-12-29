package com.jk.explore.problems.leetcode.p0572.v2;

import java.util.*;

public class SubtreeOfAnotherTree {

    public boolean isSubtree(TreeNode root, TreeNode subRoot) {
        return text(root).contains(text(subRoot));
    }

    private String text(TreeNode root) {
        StringBuilder out = new StringBuilder();
        write(root, out);
        return out.toString();
    }

    private void write(TreeNode node, StringBuilder out) {
        if (node == null) {
            out.append(",#");
            return;
        }
        out.append(',').append(node.val);
        write(node.left, out);
        write(node.right, out);
    }
}
