package com.jk.explore.problems.leetcode.p0538.v1;

import java.util.ArrayList;
import java.util.List;

public class BSTToGreaterTree {

    public TreeNode convertBST(TreeNode root) {
        List<TreeNode> nodes = new ArrayList<>();
        collect(root, nodes);
        for (int i = nodes.size() - 2; i >= 0; i--) nodes.get(i).val += nodes.get(i + 1).val;
        return root;
    }

    private void collect(TreeNode node, List<TreeNode> nodes) {
        if (node == null) return;
        collect(node.left, nodes);
        nodes.add(node);
        collect(node.right, nodes);
    }
}
