package com.jk.explore.problems.leetcode.p0086.v1;

import java.util.ArrayList;
import java.util.List;

public class PartitionList {

    public ListNode partition(ListNode head, int x) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) if (node.val < x) values.add(node.val);
        for (ListNode node = head; node != null; node = node.next) if (node.val >= x) values.add(node.val);
        int i = 0;
        for (ListNode node = head; node != null; node = node.next) node.val = values.get(i++);
        return head;
    }
}
