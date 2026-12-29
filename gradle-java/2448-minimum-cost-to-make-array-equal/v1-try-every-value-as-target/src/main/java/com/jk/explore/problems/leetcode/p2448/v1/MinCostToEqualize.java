package com.jk.explore.problems.leetcode.p2448.v1;

import java.util.*;

public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        long best = Long.MAX_VALUE;
        for (int target : nums) {
            long total = 0;
            for (int i = 0; i < nums.length; i++) total += (long) Math.abs(nums[i] - target) * cost[i];
            best = Math.min(best, total);
        }
        return best;
    }
}
