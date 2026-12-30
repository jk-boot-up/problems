package com.jk.explore.problems.leetcode.p0099.v1;

import java.util.ArrayList;
import java.util.List;

public class RecoverBST {

    public void recoverTree(TreeNode root) {
        List<TreeNode> nodes = new ArrayList<>();
        collect(root, nodes);
        int[] values = nodes.stream().mapToInt(node -> node.val).sorted().toArray();
        for (int i = 0; i < values.length; i++) nodes.get(i).val = values[i];
    }

    private void collect(TreeNode node, List<TreeNode> nodes) {
        if (node == null) return;
        collect(node.left, nodes);
        nodes.add(node);
        collect(node.right, nodes);
    }
}
