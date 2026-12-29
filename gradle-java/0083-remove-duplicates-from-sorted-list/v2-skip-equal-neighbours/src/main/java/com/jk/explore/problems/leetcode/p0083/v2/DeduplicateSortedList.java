package com.jk.explore.problems.leetcode.p0083.v2;

import java.util.*;

public class DeduplicateSortedList {

    public ListNode deleteDuplicates(ListNode head) {
        for (ListNode at = head; at != null && at.next != null; ) {
            if (at.next.val == at.val) at.next = at.next.next;
            else at = at.next;
        }
        return head;
    }
}
