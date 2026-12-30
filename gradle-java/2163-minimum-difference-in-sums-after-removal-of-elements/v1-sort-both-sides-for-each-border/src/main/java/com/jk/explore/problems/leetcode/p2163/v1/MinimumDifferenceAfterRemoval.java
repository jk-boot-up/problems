package com.jk.explore.problems.leetcode.p2163.v1;

import java.util.Arrays;

public class MinimumDifferenceAfterRemoval {

    public long minimumDifference(int[] nums) {
        int n = nums.length / 3;
        long best = Long.MAX_VALUE;
        for (int border = n; border <= 2 * n; border++) {
            int[] left = Arrays.copyOfRange(nums, 0, border), right = Arrays.copyOfRange(nums, border, 3 * n);
            Arrays.sort(left);
            Arrays.sort(right);
            long difference = 0;
            for (int i = 0; i < n; i++) difference += left[i] - right[right.length - 1 - i];
            best = Math.min(best, difference);
        }
        return best;
    }
}
