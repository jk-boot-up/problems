package com.jk.explore.problems.leetcode.p0213.v1;

import java.util.*;

public class HouseRobberII {

    public int rob(int[] nums) {
        if (nums.length == 1) return nums[0];
        return Math.max(best(nums, 0, nums.length - 1), best(nums, 1, nums.length));
    }

    private int best(int[] nums, int from, int end) {
        if (from >= end) return 0;
        return Math.max(nums[from] + best(nums, from + 2, end), best(nums, from + 1, end));
    }
}
