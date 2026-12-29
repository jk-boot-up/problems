package com.jk.explore.problems.leetcode.p1800.v1;

import java.util.*;

public class MaximumAscendingSum {

    public int maxAscendingSum(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = nums[i];
            for (int j = i + 1; j < nums.length && nums[j] > nums[j - 1]; j++) sum += nums[j];
            best = Math.max(best, sum);
        }
        return best;
    }
}
