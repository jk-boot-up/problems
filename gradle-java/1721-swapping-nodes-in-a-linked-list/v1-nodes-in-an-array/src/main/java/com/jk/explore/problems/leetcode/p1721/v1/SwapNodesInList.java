package com.jk.explore.problems.leetcode.p1721.v1;

import java.util.ArrayList;
import java.util.List;

public class SwapNodesInList {

    public ListNode swapNodes(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        ListNode a = nodes.get(k - 1), b = nodes.get(nodes.size() - k);
        int value = a.val;
        a.val = b.val;
        b.val = value;
        return head;
    }
}
