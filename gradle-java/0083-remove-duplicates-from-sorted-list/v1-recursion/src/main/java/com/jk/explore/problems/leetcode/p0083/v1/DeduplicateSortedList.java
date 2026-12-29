package com.jk.explore.problems.leetcode.p0083.v1;

import java.util.*;

public class DeduplicateSortedList {

    public ListNode deleteDuplicates(ListNode head) {
        if (head == null || head.next == null) return head;
        head.next = deleteDuplicates(head.next);
        return head.val == head.next.val ? head.next : head;
    }
}
