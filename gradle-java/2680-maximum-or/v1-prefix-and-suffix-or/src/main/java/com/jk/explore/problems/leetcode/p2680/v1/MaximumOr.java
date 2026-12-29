package com.jk.explore.problems.leetcode.p2680.v1;

import java.util.*;

public class MaximumOr {

    public long maximumOr(int[] nums, int k) {
        int n = nums.length;
        int[] suffix = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] | nums[i];
        long best = 0;
        int prefix = 0;
        for (int i = 0; i < n; i++) {
            best = Math.max(best, prefix | (long) nums[i] << k | suffix[i + 1]);
            prefix |= nums[i];
        }
        return best;
    }
}
