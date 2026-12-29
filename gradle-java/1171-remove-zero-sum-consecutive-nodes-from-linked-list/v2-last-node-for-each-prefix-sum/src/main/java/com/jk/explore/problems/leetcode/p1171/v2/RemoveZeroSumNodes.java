package com.jk.explore.problems.leetcode.p1171.v2;

import java.util.*;

public class RemoveZeroSumNodes {

    public ListNode removeZeroSumSublists(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        MyHashMap<Integer, ListNode> last = new MyHashMap<>();
        int sum = 0;
        for (ListNode n = dummy; n != null; n = n.next) last.put(sum += n.val, n);
        sum = 0;
        for (ListNode n = dummy; n != null; n = n.next) n.next = last.get(sum += n.val).next;
        return dummy.next;
    }
}
