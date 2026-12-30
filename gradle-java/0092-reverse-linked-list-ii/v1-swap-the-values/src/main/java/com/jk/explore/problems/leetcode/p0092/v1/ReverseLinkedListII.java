package com.jk.explore.problems.leetcode.p0092.v1;

import java.util.ArrayList;
import java.util.List;

public class ReverseLinkedListII {

    public ListNode reverseBetween(ListNode head, int left, int right) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        for (int i = left - 1, j = right - 1; i < j; i++, j--) {
            int t = nodes.get(i).val;
            nodes.get(i).val = nodes.get(j).val;
            nodes.get(j).val = t;
        }
        return head;
    }
}
