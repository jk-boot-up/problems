package com.jk.explore.problems.leetcode.p0993.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class CousinsInTree {

    public boolean isCousins(TreeNode root, int x, int y) {
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            int found = 0;
            for (int left = queue.size(); left > 0; left--) {
                TreeNode node = queue.poll();
                int children = 0;
                for (TreeNode child : new TreeNode[]{node.left, node.right}) {
                    if (child == null) continue;
                    queue.add(child);
                    if (child.val == x || child.val == y) children++;
                }
                if (children == 2) return false;
                found += children;
            }
            if (found > 0) return found == 2;
        }
        return false;
    }
}
