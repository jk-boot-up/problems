package com.jk.explore.problems.leetcode.p1305.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class AllElementsTwoBST {

    public List<Integer> getAllElements(TreeNode root1, TreeNode root2) {
        List<Integer> all = new ArrayList<>();
        collect(root1, all);
        collect(root2, all);
        Collections.sort(all);
        return all;
    }

    private void collect(TreeNode node, List<Integer> all) {
        if (node == null) return;
        all.add(node.val);
        collect(node.left, all);
        collect(node.right, all);
    }
}
