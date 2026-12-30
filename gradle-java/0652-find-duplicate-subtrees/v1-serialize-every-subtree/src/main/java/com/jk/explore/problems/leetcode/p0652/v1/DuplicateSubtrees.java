package com.jk.explore.problems.leetcode.p0652.v1;

import java.util.ArrayList;
import java.util.List;

public class DuplicateSubtrees {

    public List<TreeNode> findDuplicateSubtrees(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        text(root, new MyHashMap<>(), out);
        return out;
    }

    private String text(TreeNode node, MyHashMap<String, Integer> count, List<TreeNode> out) {
        if (node == null) return "#";
        String s = node.val + "(" + text(node.left, count, out) + "," + text(node.right, count, out) + ")";
        if (count.merge(s, 1, Integer::sum) == 2) out.add(node);
        return s;
    }
}
