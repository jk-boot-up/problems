package com.jk.explore.problems.leetcode.p1498.v1;

import java.util.Arrays;

public class NumSubseqSumCondition {

    public int numSubseq(int[] nums, int target) {
        Arrays.sort(nums);
        long total = 0;
        for (int i = 0; i < nums.length && 2 * nums[i] <= target; i++) {
            long ways = 1;
            for (int j = i + 1; j < nums.length && nums[i] + nums[j] <= target; j++) ways = 2 * ways % 1_000_000_007;
            total += ways;
        }
        return (int) (total % 1_000_000_007);
    }
}
