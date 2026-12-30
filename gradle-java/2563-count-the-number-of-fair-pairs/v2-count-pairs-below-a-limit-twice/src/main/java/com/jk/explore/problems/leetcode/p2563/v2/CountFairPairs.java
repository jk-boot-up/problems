package com.jk.explore.problems.leetcode.p2563.v2;

import java.util.Arrays;

public class CountFairPairs {

    public long countFairPairs(int[] nums, int lower, int upper) {
        Arrays.sort(nums);
        return countUpTo(nums, upper) - countUpTo(nums, lower - 1L);
    }

    private long countUpTo(int[] nums, long limit) {
        long pairs = 0;
        for (int l = 0, r = nums.length - 1; l < r; ) {
            if ((long) nums[l] + nums[r] <= limit) pairs += r - l++;
            else r--;
        }
        return pairs;
    }
}
