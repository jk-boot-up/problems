package com.jk.explore.problems.leetcode.p0061.v1;

import java.util.*;

public class RotateList {

    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        for (int round = k % n; round > 0; round--) {
            ListNode beforeLast = head;
            while (beforeLast.next.next != null) beforeLast = beforeLast.next;
            ListNode last = beforeLast.next;
            beforeLast.next = null;
            last.next = head;
            head = last;
        }
        return head;
    }
}
