package com.jk.explore.problems.leetcode.p2529.v2;

import java.util.*;

public class PositiveNegativeCount {

    public int maximumCount(int[] nums) {
        return Math.max(firstAtLeast(nums, 0), nums.length - firstAtLeast(nums, 1));
    }

    private int firstAtLeast(int[] nums, int target) {
        int lo = 0, hi = nums.length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] >= target) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
