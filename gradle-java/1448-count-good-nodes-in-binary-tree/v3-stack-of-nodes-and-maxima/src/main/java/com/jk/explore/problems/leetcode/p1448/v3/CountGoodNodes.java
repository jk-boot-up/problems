package com.jk.explore.problems.leetcode.p1448.v3;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class CountGoodNodes {

    private record Entry(TreeNode node, int largest) { }

    public int goodNodes(TreeNode root) {
        Deque<Entry> stack = new ArrayDeque<>(List.of(new Entry(root, root.val)));
        int good = 0;
        while (!stack.isEmpty()) {
            Entry e = stack.pop();
            if (e.node().val >= e.largest()) good++;
            int largest = Math.max(e.largest(), e.node().val);
            if (e.node().right != null) stack.push(new Entry(e.node().right, largest));
            if (e.node().left != null) stack.push(new Entry(e.node().left, largest));
        }
        return good;
    }
}
