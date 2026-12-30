package com.jk.explore.problems.leetcode.p0235.v1;

import java.util.ArrayList;
import java.util.List;

public class LowestCommonAncestorBST {

    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        List<TreeNode> a = path(root, p.val), b = path(root, q.val);
        int i = 0;
        while (i + 1 < Math.min(a.size(), b.size()) && a.get(i + 1) == b.get(i + 1)) i++;
        return a.get(i);
    }

    private List<TreeNode> path(TreeNode node, int target) {
        List<TreeNode> path = new ArrayList<>(List.of(node));
        while (node.val != target) {
            node = target < node.val ? node.left : node.right;
            path.add(node);
        }
        return path;
    }
}
