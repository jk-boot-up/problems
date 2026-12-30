package com.jk.explore.problems.leetcode.p2009.v2;

import java.util.Arrays;

public class MakeArrayContinuous {

    public int minOperations(int[] nums) {
        int n = nums.length, m = 1, keep = 0;
        Arrays.sort(nums);
        for (int i = 1; i < n; i++) if (nums[i] != nums[i - 1]) nums[m++] = nums[i];
        for (int from = 0, to = 0; to < m; to++) {
            while (nums[to] - nums[from] >= n) from++;
            keep = Math.max(keep, to - from + 1);
        }
        return n - keep;
    }
}
