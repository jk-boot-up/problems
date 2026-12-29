package com.jk.explore.problems.leetcode.p0628.v1;

import java.util.*;

public class MaximumProductOfThree {

    public int maximumProduct(int[] nums) {
        int n = nums.length, best = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++) best = Math.max(best, nums[i] * nums[j] * nums[k]);
        return best;
    }
}
