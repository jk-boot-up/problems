package com.jk.explore.problems.leetcode.p0257.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class BinaryTreePaths {

    public List<String> binaryTreePaths(TreeNode root) {
        List<String> out = new ArrayList<>();
        Deque<TreeNode> nodes = new ArrayDeque<>(List.of(root));
        Deque<String> texts = new ArrayDeque<>(List.of("" + root.val));
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.pop();
            String text = texts.pop();
            if (node.left == null && node.right == null) out.add(text);
            for (TreeNode child : new TreeNode[]{node.right, node.left}) {
                if (child == null) continue;
                nodes.push(child);
                texts.push(text + "->" + child.val);
            }
        }
        return out;
    }
}
