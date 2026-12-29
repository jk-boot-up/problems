package com.jk.explore.problems.leetcode.p2095.v1;

import java.util.*;

public class DeleteMiddleNode {

    public ListNode deleteMiddle(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        if (n == 1) return null;
        ListNode before = head;
        for (int i = 1; i < n / 2; i++) before = before.next;
        before.next = before.next.next;
        return head;
    }
}
