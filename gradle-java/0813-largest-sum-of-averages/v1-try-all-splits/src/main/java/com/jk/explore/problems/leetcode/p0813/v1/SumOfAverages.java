package com.jk.explore.problems.leetcode.p0813.v1;

import java.util.*;

public class SumOfAverages {

    public double largestSumOfAverages(int[] nums, int k) {
        return split(nums, 0, k);
    }

    private double split(int[] nums, int from, int k) {
        if (from == nums.length) return 0;
        if (k == 0) return Double.NEGATIVE_INFINITY;
        double best = 0, sum = 0;
        for (int to = from; to < nums.length; to++) {
            sum += nums[to];
            best = Math.max(best, sum / (to - from + 1) + split(nums, to + 1, k - 1));
        }
        return best;
    }
}
