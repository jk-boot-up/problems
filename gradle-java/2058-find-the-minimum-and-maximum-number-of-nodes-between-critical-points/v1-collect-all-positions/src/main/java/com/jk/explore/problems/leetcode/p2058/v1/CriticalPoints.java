package com.jk.explore.problems.leetcode.p2058.v1;

import java.util.ArrayList;
import java.util.List;

public class CriticalPoints {

    public int[] nodesBetweenCriticalPoints(ListNode head) {
        List<Integer> points = new ArrayList<>();
        int at = 1;
        for (ListNode a = head; a.next.next != null; a = a.next, at++) {
            int x = a.val, y = a.next.val, z = a.next.next.val;
            if (y > x && y > z || y < x && y < z) points.add(at);
        }
        if (points.size() < 2) return new int[]{-1, -1};
        int smallest = Integer.MAX_VALUE;
        for (int i = 1; i < points.size(); i++) smallest = Math.min(smallest, points.get(i) - points.get(i - 1));
        return new int[]{smallest, points.getLast() - points.getFirst()};
    }
}
