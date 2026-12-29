package com.jk.explore.problems.leetcode.p3026.v1;

import java.util.*;

public class GoodSubarraySum {

    public long maximumSubarraySum(int[] nums, int k) {
        long best = Long.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (Math.abs((long) nums[i] - nums[j]) == k) best = Math.max(best, sum);
            }
        }
        return best == Long.MIN_VALUE ? 0 : best;
    }
}
