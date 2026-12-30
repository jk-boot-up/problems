package com.jk.explore.problems.leetcode.p1984.v2;

import java.util.Arrays;

public class MinimumScoreDifference {

    public int minimumDifference(int[] nums, int k) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int best = Integer.MAX_VALUE;
        for (int i = k - 1; i < sorted.length; i++) best = Math.min(best, sorted[i] - sorted[i - k + 1]);
        return best;
    }
}
