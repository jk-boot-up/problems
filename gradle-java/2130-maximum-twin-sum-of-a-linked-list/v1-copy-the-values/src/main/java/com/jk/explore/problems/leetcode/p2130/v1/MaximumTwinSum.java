package com.jk.explore.problems.leetcode.p2130.v1;

import java.util.ArrayList;
import java.util.List;

public class MaximumTwinSum {

    public int pairSum(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) values.add(node.val);
        int best = 0;
        for (int i = 0, j = values.size() - 1; i < j; i++, j--) best = Math.max(best, values.get(i) + values.get(j));
        return best;
    }
}
