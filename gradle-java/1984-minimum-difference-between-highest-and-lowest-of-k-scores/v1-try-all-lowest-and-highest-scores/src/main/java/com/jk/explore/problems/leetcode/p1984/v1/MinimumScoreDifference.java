package com.jk.explore.problems.leetcode.p1984.v1;

import java.util.*;

public class MinimumScoreDifference {

    public int minimumDifference(int[] nums, int k) {
        int best = Integer.MAX_VALUE;
        for (int low : nums) {
            for (int high : nums) {
                if (high < low || high - low >= best) continue;
                int inside = 0;
                for (int x : nums) if (low <= x && x <= high) inside++;
                if (inside >= k) best = high - low;
            }
        }
        return best;
    }
}
