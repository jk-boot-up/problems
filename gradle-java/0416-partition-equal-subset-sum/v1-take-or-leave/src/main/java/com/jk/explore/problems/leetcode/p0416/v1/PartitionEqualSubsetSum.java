package com.jk.explore.problems.leetcode.p0416.v1;

import java.util.Arrays;

public class PartitionEqualSubsetSum {

    public boolean canPartition(int[] nums) {
        int total = Arrays.stream(nums).sum();
        return total % 2 == 0 && reach(nums, 0, total / 2);
    }

    private boolean reach(int[] nums, int i, int left) {
        if (left == 0) return true;
        if (left < 0 || i == nums.length) return false;
        return reach(nums, i + 1, left - nums[i]) || reach(nums, i + 1, left);
    }
}
