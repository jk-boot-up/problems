package com.jk.explore.problems.leetcode.p2058.v2;

import java.util.*;

public class CriticalPoints {

    public int[] nodesBetweenCriticalPoints(ListNode head) {
        int first = 0, last = 0, smallest = Integer.MAX_VALUE;
        ListNode node = head.next;
        for (int before = head.val, at = 1; node.next != null; at++) {
            int x = node.val, after = node.next.val;
            if (x > Math.max(before, after) || x < Math.min(before, after)) {
                if (first == 0) first = at;
                else smallest = Math.min(smallest, at - last);
                last = at;
            }
            before = x;
            node = node.next;
        }
        return first == last ? new int[]{-1, -1} : new int[]{smallest, last - first};
    }
}
