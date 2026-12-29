package com.jk.explore.problems.leetcode.p0203.v2;

import java.util.*;

public class RemoveListElements {

    public ListNode removeElements(ListNode head, int val) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode at = dummy; at.next != null; ) {
            if (at.next.val == val) at.next = at.next.next;
            else at = at.next;
        }
        return dummy.next;
    }
}
