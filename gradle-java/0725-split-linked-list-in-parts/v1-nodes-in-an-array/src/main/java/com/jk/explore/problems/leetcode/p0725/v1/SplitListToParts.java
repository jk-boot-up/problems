package com.jk.explore.problems.leetcode.p0725.v1;

import java.util.ArrayList;
import java.util.List;

public class SplitListToParts {

    public ListNode[] splitListToParts(ListNode head, int k) {
        List<ListNode> nodes = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) nodes.add(node);
        int n = nodes.size();
        ListNode[] parts = new ListNode[k];
        for (int i = 0; i < k; i++) {
            int start = i * (n / k) + Math.min(i, n % k);
            if (start >= n) break;
            parts[i] = nodes.get(start);
            if (start > 0) nodes.get(start - 1).next = null;
        }
        return parts;
    }
}
