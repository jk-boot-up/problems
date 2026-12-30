package com.jk.explore.problems.leetcode.p0894.v1;

import java.util.ArrayList;
import java.util.List;

public class FullBinaryTrees {

    public List<TreeNode> allPossibleFBT(int n) {
        if (n == 1) return List.of(new TreeNode(0));
        List<TreeNode> trees = new ArrayList<>();
        for (int left = 1; left < n - 1 && n % 2 == 1; left += 2) {
            List<TreeNode> rights = allPossibleFBT(n - 1 - left);
            for (TreeNode l : allPossibleFBT(left)) {
                for (TreeNode r : rights) {
                    TreeNode root = new TreeNode(0);
                    root.left = l;
                    root.right = r;
                    trees.add(root);
                }
            }
        }
        return trees;
    }
}
