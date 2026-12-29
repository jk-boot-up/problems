package com.jk.explore.problems.leetcode.p2342.v1;

import java.util.*;

public class EqualDigitSum {

    public int maximumSum(int[] nums) {
        int n = nums.length, best = -1;
        int[] sum = new int[n];
        for (int i = 0; i < n; i++) {
            for (int rest = nums[i]; rest > 0; rest /= 10) sum[i] += rest % 10;
            for (int j = 0; j < i; j++) if (sum[i] == sum[j]) best = Math.max(best, nums[i] + nums[j]);
        }
        return best;
    }
}
