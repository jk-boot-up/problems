package com.jk.explore.problems.leetcode.p0918.v1;

import java.util.*;

public class MaximumCircularSubarray {

    public int maxSubarraySumCircular(int[] nums) {
        int n = nums.length, best = nums[0];
        for (int start = 0; start < n; start++) {
            int sum = 0;
            for (int length = 0; length < n; length++) {
                sum += nums[(start + length) % n];
                best = Math.max(best, sum);
            }
        }
        return best;
    }
}
