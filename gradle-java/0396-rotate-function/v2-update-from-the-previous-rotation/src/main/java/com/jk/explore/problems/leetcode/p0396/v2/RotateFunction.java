package com.jk.explore.problems.leetcode.p0396.v2;

import java.util.*;

public class RotateFunction {

    public int maxRotateFunction(int[] nums) {
        int n = nums.length, sum = 0, f = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            f += i * nums[i];
        }
        int best = f;
        for (int k = 1; k < n; k++) {
            f += sum - n * nums[n - k];
            best = Math.max(best, f);
        }
        return best;
    }
}
