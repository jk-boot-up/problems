package com.jk.explore.problems.leetcode.p0203.v1;

import java.util.*;

public class RemoveListElements {

    public ListNode removeElements(ListNode head, int val) {
        if (head == null) return null;
        head.next = removeElements(head.next, val);
        return head.val == val ? head.next : head;
    }
}
