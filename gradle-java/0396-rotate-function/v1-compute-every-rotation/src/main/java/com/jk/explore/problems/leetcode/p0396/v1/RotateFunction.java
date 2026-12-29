package com.jk.explore.problems.leetcode.p0396.v1;

import java.util.*;

public class RotateFunction {

    public int maxRotateFunction(int[] nums) {
        int n = nums.length, best = Integer.MIN_VALUE;
        for (int k = 0; k < n; k++) {
            int f = 0;
            for (int i = 0; i < n; i++) f += i * nums[(i - k + n) % n];
            best = Math.max(best, f);
        }
        return best;
    }
}
