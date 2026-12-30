package com.jk.explore.problems.leetcode.p0109.v2;

import java.util.ArrayList;
import java.util.List;

public class SortedListToBST {

    public TreeNode sortedListToBST(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (; head != null; head = head.next) values.add(head.val);
        return build(values, 0, values.size() - 1);
    }

    private TreeNode build(List<Integer> values, int from, int to) {
        if (from > to) return null;
        int middle = (from + to) >>> 1;
        TreeNode root = new TreeNode(values.get(middle));
        root.left = build(values, from, middle - 1);
        root.right = build(values, middle + 1, to);
        return root;
    }
}
