package com.jk.explore.problems.leetcode.p0082.v1;

import java.util.*;

public class RemoveDuplicatesListII {

    public ListNode deleteDuplicates(ListNode head) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (ListNode node = head; node != null; node = node.next) count.merge(node.val, 1, Integer::sum);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (ListNode node = head; node != null; node = node.next) {
            if (count.get(node.val) > 1) continue;
            tail.next = node;
            tail = node;
        }
        tail.next = null;
        return dummy.next;
    }
}
