package com.jk.explore.problems.leetcode.p0237.v1;

import java.util.*;

public class DeleteNode {

    public void deleteNode(ListNode node) {
        while (true) {
            node.val = node.next.val;
            if (node.next.next == null) break;
            node = node.next;
        }
        node.next = null;
    }
}
