package com.jk.explore.problems.leetcode.p1028.v1;

import java.util.*;

public class RecoverTree {

    private String s;
    private int at;

    public TreeNode recoverFromPreorder(String traversal) {
        s = traversal;
        at = 0;
        return read(0);
    }

    private TreeNode read(int depth) {
        int dashes = 0;
        while (at + dashes < s.length() && s.charAt(at + dashes) == '-') dashes++;
        if (dashes != depth || at == s.length()) return null;
        at += dashes;
        int value = 0;
        while (at < s.length() && s.charAt(at) != '-') value = 10 * value + s.charAt(at++) - '0';
        TreeNode node = new TreeNode(value);
        node.left = read(depth + 1);
        node.right = read(depth + 1);
        return node;
    }
}
