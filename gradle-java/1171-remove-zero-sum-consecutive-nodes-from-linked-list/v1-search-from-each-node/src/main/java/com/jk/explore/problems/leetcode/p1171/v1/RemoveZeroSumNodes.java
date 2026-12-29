package com.jk.explore.problems.leetcode.p1171.v1;

import java.util.*;

public class RemoveZeroSumNodes {

    public ListNode removeZeroSumSublists(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode before = dummy; before != null; before = before.next) {
            int sum = 0;
            for (ListNode n = before.next; n != null; n = n.next) {
                sum += n.val;
                if (sum == 0) before.next = n.next;
            }
        }
        return dummy.next;
    }
}
