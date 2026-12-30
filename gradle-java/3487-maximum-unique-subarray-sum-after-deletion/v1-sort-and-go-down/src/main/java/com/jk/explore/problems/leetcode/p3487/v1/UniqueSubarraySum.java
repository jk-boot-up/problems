package com.jk.explore.problems.leetcode.p3487.v1;

import java.util.Arrays;

public class UniqueSubarraySum {

    public int maxSum(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int sum = sorted[sorted.length - 1];
        for (int i = sorted.length - 2; i >= 0 && sorted[i] > 0; i--) if (sorted[i] != sorted[i + 1]) sum += sorted[i];
        return sum;
    }
}
