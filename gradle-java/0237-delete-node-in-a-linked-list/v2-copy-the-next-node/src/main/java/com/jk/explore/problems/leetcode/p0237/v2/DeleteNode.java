package com.jk.explore.problems.leetcode.p0237.v2;

public class DeleteNode {

    public void deleteNode(ListNode node) {
        node.val = node.next.val;
        node.next = node.next.next;
    }
}
