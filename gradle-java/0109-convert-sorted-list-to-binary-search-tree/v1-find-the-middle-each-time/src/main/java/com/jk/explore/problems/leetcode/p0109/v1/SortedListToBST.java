package com.jk.explore.problems.leetcode.p0109.v1;

import java.util.*;

public class SortedListToBST {

    public TreeNode sortedListToBST(ListNode head) {
        return build(head, null);
    }

    private TreeNode build(ListNode from, ListNode end) {
        if (from == end) return null;
        ListNode slow = from, fast = from;
        while (fast != end && fast.next != end) {
            slow = slow.next;
            fast = fast.next.next;
        }
        TreeNode root = new TreeNode(slow.val);
        root.left = build(from, slow);
        root.right = build(slow.next, end);
        return root;
    }
}
