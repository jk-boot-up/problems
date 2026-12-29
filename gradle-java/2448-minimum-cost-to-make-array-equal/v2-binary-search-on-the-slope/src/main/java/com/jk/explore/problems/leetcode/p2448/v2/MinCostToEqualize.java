package com.jk.explore.problems.leetcode.p2448.v2;

import java.util.*;

public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int x : nums) {
            lo = Math.min(lo, x);
            hi = Math.max(hi, x);
        }
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (total(nums, cost, mid) > total(nums, cost, mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        return total(nums, cost, lo);
    }

    private long total(int[] nums, int[] cost, int target) {
        long sum = 0;
        for (int i = 0; i < nums.length; i++) sum += (long) Math.abs(nums[i] - target) * cost[i];
        return sum;
    }
}
