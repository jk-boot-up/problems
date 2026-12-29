package com.jk.explore.problems.leetcode.p0725.v2;

import java.util.*;

public class SplitListToParts {

    public ListNode[] splitListToParts(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode[] parts = new ListNode[k];
        ListNode node = head;
        for (int i = 0; i < k && node != null; i++) {
            parts[i] = node;
            int size = n / k + (i < n % k ? 1 : 0);
            for (int s = 1; s < size; s++) node = node.next;
            ListNode next = node.next;
            node.next = null;
            node = next;
        }
        return parts;
    }
}
