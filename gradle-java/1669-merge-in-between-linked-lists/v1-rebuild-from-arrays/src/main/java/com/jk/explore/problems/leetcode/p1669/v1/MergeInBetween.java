package com.jk.explore.problems.leetcode.p1669.v1;

import java.util.ArrayList;
import java.util.List;

public class MergeInBetween {

    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        List<Integer> values = new ArrayList<>();
        int i = 0;
        for (ListNode n = list1; n != null; n = n.next, i++) {
            if (i == a) for (ListNode m = list2; m != null; m = m.next) values.add(m.val);
            if (i < a || i > b) values.add(n.val);
        }
        ListNode head = null;
        for (int k = values.size() - 1; k >= 0; k--) {
            ListNode n = new ListNode(values.get(k));
            n.next = head;
            head = n;
        }
        return head;
    }
}
