package com.jk.explore.problems.leetcode.p0328.v1;

import java.util.ArrayList;
import java.util.List;

public class OddEvenLinkedList {

    public ListNode oddEvenList(ListNode head) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int start = 0; start < 2; start++) {
            for (int i = start; i < nodes.size(); i += 2) {
                tail.next = nodes.get(i);
                tail = tail.next;
            }
        }
        tail.next = null;
        return dummy.next;
    }
}
