package com.jk.explore.problems.leetcode.p2918.v1;

import java.util.Arrays;

public class MinimumEqualSum {

    public long minSum(int[] nums1, int[] nums2) {
        long[] a = fill(nums1), b = fill(nums2);
        long sumA = Arrays.stream(a).sum(), sumB = Arrays.stream(b).sum();
        int[] nums = sumA < sumB ? nums1 : nums2;
        long[] smaller = sumA < sumB ? a : b;
        long missing = Math.abs(sumA - sumB);
        int zero = nums.length - 1;
        while (zero >= 0 && nums[zero] != 0) zero--;
        if (missing > 0 && zero < 0) return -1;
        if (missing > 0) smaller[zero] += missing;
        return Arrays.stream(smaller).sum();
    }

    private long[] fill(int[] nums) {
        long[] filled = new long[nums.length];
        for (int i = 0; i < nums.length; i++) filled[i] = nums[i] == 0 ? 1 : nums[i];
        return filled;
    }
}
