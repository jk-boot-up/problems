package com.jk.explore.problems.leetcode.p1609.v2;

import java.util.ArrayList;
import java.util.List;

public class EvenOddTree {

    public boolean isEvenOddTree(TreeNode root) {
        return fits(root, 0, new ArrayList<>());
    }

    private boolean fits(TreeNode node, int depth, List<Integer> last) {
        if (node == null) return true;
        boolean even = depth % 2 == 0;
        if (even == (node.val % 2 == 0)) return false;
        if (depth == last.size()) {
            last.add(node.val);
        } else {
            if (even ? node.val <= last.get(depth) : node.val >= last.get(depth)) return false;
            last.set(depth, node.val);
        }
        return fits(node.left, depth + 1, last) && fits(node.right, depth + 1, last);
    }
}
