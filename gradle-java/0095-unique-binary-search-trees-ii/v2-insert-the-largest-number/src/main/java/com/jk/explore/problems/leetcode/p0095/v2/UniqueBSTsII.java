package com.jk.explore.problems.leetcode.p0095.v2;

import java.util.ArrayList;
import java.util.List;

public class UniqueBSTsII {

    public List<TreeNode> generateTrees(int n) {
        List<TreeNode> trees = new ArrayList<>();
        trees.add(null);
        for (int x = 1; x <= n; x++) {
            List<TreeNode> larger = new ArrayList<>();
            for (TreeNode tree : trees) {
                int places = 1;
                for (TreeNode node = tree; node != null; node = node.right) places++;
                for (int depth = 0; depth < places; depth++) larger.add(insert(tree, depth, x));
            }
            trees = larger;
        }
        return trees;
    }

    private TreeNode insert(TreeNode tree, int depth, int x) {
        TreeNode node = new TreeNode(depth == 0 ? x : tree.val);
        node.left = depth == 0 ? tree : tree.left;
        if (depth > 0) node.right = insert(tree.right, depth - 1, x);
        return node;
    }
}
