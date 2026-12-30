package com.jk.explore.problems.leetcode.p1110.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class DeleteNodesForest {

    public List<TreeNode> delNodes(TreeNode root, int[] toDelete) {
        MyHashSet<Integer> deleted = new MyHashSet<>();
        for (int x : toDelete) deleted.add(x);
        List<TreeNode> roots = new ArrayList<>();
        if (!deleted.contains(root.val)) roots.add(root);
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            for (TreeNode child : new TreeNode[]{node.left, node.right}) {
                if (child == null) continue;
                queue.add(child);
                if (deleted.contains(child.val)) {
                    if (child == node.left) node.left = null;
                    else node.right = null;
                } else if (deleted.contains(node.val)) {
                    roots.add(child);
                }
            }
        }
        return roots;
    }
}
