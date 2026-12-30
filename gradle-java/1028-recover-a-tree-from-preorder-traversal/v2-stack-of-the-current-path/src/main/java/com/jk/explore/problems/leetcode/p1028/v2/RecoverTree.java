package com.jk.explore.problems.leetcode.p1028.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class RecoverTree {

    public TreeNode recoverFromPreorder(String traversal) {
        Deque<TreeNode> path = new ArrayDeque<>();
        for (int i = 0; i < traversal.length(); ) {
            int depth = 0, value = 0;
            for (; traversal.charAt(i) == '-'; i++) depth++;
            for (; i < traversal.length() && traversal.charAt(i) != '-'; i++) value = 10 * value + traversal.charAt(i) - '0';
            TreeNode node = new TreeNode(value);
            while (path.size() > depth) path.pop();
            if (depth > 0) {
                TreeNode parent = path.peek();
                if (parent.left == null) parent.left = node;
                else parent.right = node;
            }
            path.push(node);
        }
        return path.peekLast();
    }
}
