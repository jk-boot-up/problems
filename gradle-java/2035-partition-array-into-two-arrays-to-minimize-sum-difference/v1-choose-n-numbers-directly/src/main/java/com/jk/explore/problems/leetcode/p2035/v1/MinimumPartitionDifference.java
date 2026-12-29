package com.jk.explore.problems.leetcode.p2035.v1;

import java.util.*;

public class MinimumPartitionDifference {

    public int minimumDifference(int[] nums) {
        return choose(nums, 0, nums.length / 2, nums.length / 2, 0);
    }

    private int choose(int[] nums, int i, int plus, int minus, int diff) {
        if (i == nums.length) return Math.abs(diff);
        int best = Integer.MAX_VALUE;
        if (plus > 0) best = choose(nums, i + 1, plus - 1, minus, diff + nums[i]);
        if (minus > 0) best = Math.min(best, choose(nums, i + 1, plus, minus - 1, diff - nums[i]));
        return best;
    }
}
