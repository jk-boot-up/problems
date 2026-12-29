package com.jk.explore.problems.leetcode.p2096.v2;

import java.util.*;

public class TreeDirections {

    public String getDirections(TreeNode root, int startValue, int destValue) {
        StringBuilder start = new StringBuilder(), dest = new StringBuilder();
        find(root, startValue, start);
        find(root, destValue, dest);
        int common = 0;
        while (common < start.length() && common < dest.length() && start.charAt(common) == dest.charAt(common)) common++;
        return "U".repeat(start.length() - common) + dest.substring(common);
    }

    private boolean find(TreeNode node, int value, StringBuilder path) {
        if (node == null) return false;
        if (node.val == value) return true;
        path.append('L');
        if (find(node.left, value, path)) return true;
        path.setCharAt(path.length() - 1, 'R');
        if (find(node.right, value, path)) return true;
        path.setLength(path.length() - 1);
        return false;
    }
}
