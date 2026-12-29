package com.jk.explore.problems.leetcode.p2342.v2;

import java.util.*;

public class EqualDigitSum {

    public int maximumSum(int[] nums) {
        int[] largest = new int[82];
        int best = -1;
        for (int x : nums) {
            int sum = 0;
            for (int rest = x; rest > 0; rest /= 10) sum += rest % 10;
            if (largest[sum] > 0) best = Math.max(best, largest[sum] + x);
            largest[sum] = Math.max(largest[sum], x);
        }
        return best;
    }
}
