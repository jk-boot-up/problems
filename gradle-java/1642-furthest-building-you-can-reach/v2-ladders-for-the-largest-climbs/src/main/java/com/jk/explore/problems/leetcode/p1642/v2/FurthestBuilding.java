package com.jk.explore.problems.leetcode.p1642.v2;

import java.util.PriorityQueue;

public class FurthestBuilding {

    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> onLadders = new PriorityQueue<>();
        for (int i = 0; i + 1 < heights.length; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            onLadders.add(climb);
            if (onLadders.size() > ladders) bricks -= onLadders.poll();
            if (bricks < 0) return i;
        }
        return heights.length - 1;
    }
}
