package com.jk.explore.problems.leetcode.p0147.v1;

import java.util.*;

public class InsertionSortList {

    public ListNode insertionSortList(ListNode head) {
        int[] values = ListNode.toArray(head);
        for (int i = 1; i < values.length; i++) {
            int x = values[i], j = i;
            for (; j > 0 && values[j - 1] > x; j--) values[j] = values[j - 1];
            values[j] = x;
        }
        int i = 0;
        for (ListNode node = head; node != null; node = node.next) node.val = values[i++];
        return head;
    }
}
