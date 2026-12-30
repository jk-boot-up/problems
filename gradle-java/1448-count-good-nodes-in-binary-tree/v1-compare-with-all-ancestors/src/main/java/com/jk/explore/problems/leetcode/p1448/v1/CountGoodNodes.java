package com.jk.explore.problems.leetcode.p1448.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class CountGoodNodes {

    public int goodNodes(TreeNode root) {
        return count(root, new ArrayDeque<>());
    }

    private int count(TreeNode node, Deque<Integer> way) {
        if (node == null) return 0;
        int good = 1;
        for (int above : way) if (above > node.val) good = 0;
        way.push(node.val);
        good += count(node.left, way) + count(node.right, way);
        way.pop();
        return good;
    }
}
