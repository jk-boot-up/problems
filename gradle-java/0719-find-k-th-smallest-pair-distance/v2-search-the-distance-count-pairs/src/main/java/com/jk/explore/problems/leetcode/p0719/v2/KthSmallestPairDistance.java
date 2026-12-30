package com.jk.explore.problems.leetcode.p0719.v2;

import java.util.Arrays;

public class KthSmallestPairDistance {

    public int smallestDistancePair(int[] nums, int k) {
        Arrays.sort(nums);
        int lo = 0, hi = nums[nums.length - 1] - nums[0];
        while (lo < hi) {
            int limit = (lo + hi) >>> 1, pairs = 0;
            for (int l = 0, r = 1; r < nums.length; r++) {
                while (nums[r] - nums[l] > limit) l++;
                pairs += r - l;
            }
            if (pairs >= k) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
