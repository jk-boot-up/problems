package com.jk.explore.problems.leetcode.p0494.v1;

import java.util.*;

public class TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        return count(nums, 0, target);
    }

    private int count(int[] nums, int i, int left) {
        if (i == nums.length) return left == 0 ? 1 : 0;
        return count(nums, i + 1, left - nums[i]) + count(nums, i + 1, left + nums[i]);
    }
}
