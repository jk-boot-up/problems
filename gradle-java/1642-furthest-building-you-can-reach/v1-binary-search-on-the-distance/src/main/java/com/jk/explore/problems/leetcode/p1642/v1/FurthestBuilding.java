package com.jk.explore.problems.leetcode.p1642.v1;

import java.util.Arrays;

public class FurthestBuilding {

    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        int lo = 0, hi = heights.length - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (reachable(heights, mid, bricks, ladders)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean reachable(int[] h, int target, int bricks, int ladders) {
        int[] climbs = new int[target];
        for (int i = 0; i < target; i++) climbs[i] = Math.max(0, h[i + 1] - h[i]);
        Arrays.sort(climbs);
        long need = 0;
        for (int i = 0; i < target - ladders; i++) need += climbs[i];
        return need <= bricks;
    }
}
