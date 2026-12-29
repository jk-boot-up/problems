package com.jk.explore.problems.leetcode.p0084.v1;

import java.util.*;

public class LargestRectangleHistogram {

    public int largestRectangleArea(int[] heights) {
        int best = 0;
        for (int left = 0; left < heights.length; left++) {
            int lowest = heights[left];
            for (int right = left; right < heights.length; right++) {
                lowest = Math.min(lowest, heights[right]);
                best = Math.max(best, lowest * (right - left + 1));
            }
        }
        return best;
    }
}
