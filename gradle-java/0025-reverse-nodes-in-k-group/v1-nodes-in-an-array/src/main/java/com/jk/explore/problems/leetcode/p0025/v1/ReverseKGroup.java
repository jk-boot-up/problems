package com.jk.explore.problems.leetcode.p0025.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ReverseKGroup {

    public ListNode reverseKGroup(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        for (int start = 0; start + k <= nodes.size(); start += k) Collections.reverse(nodes.subList(start, start + k));
        for (int i = 0; i < nodes.size(); i++) nodes.get(i).next = i + 1 < nodes.size() ? nodes.get(i + 1) : null;
        return nodes.isEmpty() ? null : nodes.getFirst();
    }
}
