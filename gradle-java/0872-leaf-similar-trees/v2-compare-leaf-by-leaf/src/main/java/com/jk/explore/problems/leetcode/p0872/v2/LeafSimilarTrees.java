package com.jk.explore.problems.leetcode.p0872.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class LeafSimilarTrees {

    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        Deque<TreeNode> a = new ArrayDeque<>(List.of(root1)), b = new ArrayDeque<>(List.of(root2));
        while (!a.isEmpty() && !b.isEmpty()) if (nextLeaf(a) != nextLeaf(b)) return false;
        return a.isEmpty() && b.isEmpty();
    }

    private int nextLeaf(Deque<TreeNode> stack) {
        while (true) {
            TreeNode node = stack.pop();
            if (node.left == null && node.right == null) return node.val;
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
    }
}
