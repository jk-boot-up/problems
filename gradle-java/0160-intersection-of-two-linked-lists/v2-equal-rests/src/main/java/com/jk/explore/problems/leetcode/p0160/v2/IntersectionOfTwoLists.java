package com.jk.explore.problems.leetcode.p0160.v2;

import java.util.*;

public class IntersectionOfTwoLists {

    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        int extra = length(headA) - length(headB);
        for (; extra > 0; extra--) headA = headA.next;
        for (; extra < 0; extra++) headB = headB.next;
        while (headA != headB) {
            headA = headA.next;
            headB = headB.next;
        }
        return headA;
    }

    private int length(ListNode node) {
        int length = 0;
        for (; node != null; node = node.next) length++;
        return length;
    }
}
