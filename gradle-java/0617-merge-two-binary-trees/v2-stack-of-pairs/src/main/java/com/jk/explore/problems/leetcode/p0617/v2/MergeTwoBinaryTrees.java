package com.jk.explore.problems.leetcode.p0617.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class MergeTwoBinaryTrees {

    private record Pair(TreeNode a, TreeNode b) { }

    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        Deque<Pair> stack = new ArrayDeque<>(List.of(new Pair(root1, root2)));
        while (!stack.isEmpty()) {
            Pair p = stack.pop();
            p.a().val += p.b().val;
            if (p.a().right == null) p.a().right = p.b().right;
            else if (p.b().right != null) stack.push(new Pair(p.a().right, p.b().right));
            if (p.a().left == null) p.a().left = p.b().left;
            else if (p.b().left != null) stack.push(new Pair(p.a().left, p.b().left));
        }
        return root1;
    }
}
