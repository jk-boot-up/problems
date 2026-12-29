package com.jk.explore.problems.leetcode.p0643.v1;

import java.util.*;

public class MaximumAverageSubarray {

    public double findMaxAverage(int[] nums, int k) {
        int best = Integer.MIN_VALUE;
        for (int start = 0; start + k <= nums.length; start++) {
            int sum = 0;
            for (int i = start; i < start + k; i++) sum += nums[i];
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }
}
