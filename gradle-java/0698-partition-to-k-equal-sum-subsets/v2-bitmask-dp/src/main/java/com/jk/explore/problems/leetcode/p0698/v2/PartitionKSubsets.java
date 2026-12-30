package com.jk.explore.problems.leetcode.p0698.v2;

import java.util.Arrays;

public class PartitionKSubsets {

    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0, n = nums.length;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int target = sum / k;
        int[] fill = new int[1 << n];
        Arrays.fill(fill, -1);
        fill[0] = 0;
        for (int mask = 0; mask < 1 << n; mask++) {
            if (fill[mask] < 0) continue;
            for (int i = 0; i < n; i++)
                if ((mask >> i & 1) == 0 && fill[mask] + nums[i] <= target) fill[mask | 1 << i] = (fill[mask] + nums[i]) % target;
        }
        return fill[(1 << n) - 1] == 0;
    }
}
