package com.jk.explore.problems.leetcode.p0863.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class DistanceK {

    private List<Integer> found;

    public List<Integer> distanceK(TreeNode root, TreeNode target, int k) {
        found = new ArrayList<>();
        search(root, target, k);
        Collections.sort(found);
        return found;
    }

    private int search(TreeNode node, TreeNode target, int k) {
        if (node == null) return -1;
        if (node == target) {
            collect(node, k);
            return 0;
        }
        int left = search(node.left, target, k);
        int right = left >= 0 ? -1 : search(node.right, target, k);
        if (left < 0 && right < 0) return -1;
        int distance = Math.max(left, right) + 1;
        if (distance == k) found.add(node.val);
        else collect(left >= 0 ? node.right : node.left, k - distance - 1);
        return distance;
    }

    private void collect(TreeNode node, int depth) {
        if (node == null || depth < 0) return;
        if (depth == 0) found.add(node.val);
        collect(node.left, depth - 1);
        collect(node.right, depth - 1);
    }
}
