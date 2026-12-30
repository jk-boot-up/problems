package com.jk.explore.problems.leetcode.p0143.v1;

import java.util.ArrayList;
import java.util.List;

public class ReorderList {

    public void reorderList(ListNode head) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        int i = 0, j = nodes.size() - 1;
        while (i < j) {
            nodes.get(i++).next = nodes.get(j);
            if (i < j) nodes.get(j--).next = nodes.get(i);
        }
        nodes.get(i).next = null;
    }
}
