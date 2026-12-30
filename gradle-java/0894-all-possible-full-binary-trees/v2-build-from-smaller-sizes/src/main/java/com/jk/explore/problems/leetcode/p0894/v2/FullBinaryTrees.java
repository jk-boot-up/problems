package com.jk.explore.problems.leetcode.p0894.v2;

import java.util.ArrayList;
import java.util.List;

public class FullBinaryTrees {

    public List<TreeNode> allPossibleFBT(int n) {
        if (n % 2 == 0) return List.of();
        List<List<TreeNode>> bySize = new ArrayList<>(); // index k holds the size 2k + 1
        bySize.add(List.of(new TreeNode(0)));
        for (int k = 1; 2 * k + 1 <= n; k++) {
            List<TreeNode> trees = new ArrayList<>();
            for (int left = 0; left < k; left++) {
                for (TreeNode l : bySize.get(left)) {
                    for (TreeNode r : bySize.get(k - 1 - left)) {
                        TreeNode root = new TreeNode(0);
                        root.left = l;
                        root.right = r;
                        trees.add(root);
                    }
                }
            }
            bySize.add(trees);
        }
        return bySize.getLast();
    }
}
