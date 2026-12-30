package com.jk.explore.problems.leetcode.p2616.v2;

import java.util.Arrays;

public class MinimizeMaxPairDifference {

    public int minimizeMax(int[] nums, int p) {
        Arrays.sort(nums);
        int lo = 0, hi = nums[nums.length - 1] - nums[0];
        while (lo < hi) {
            int limit = lo + (hi - lo) / 2, pairs = 0;
            for (int i = 1; i < nums.length; i++) {
                if (nums[i] - nums[i - 1] > limit) continue;
                pairs++;
                i++;
            }
            if (pairs >= p) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
