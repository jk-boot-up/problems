package com.jk.explore.problems.leetcode.p0813.v2;

import java.util.*;

public class SumOfAverages {

    public double largestSumOfAverages(int[] nums, int k) {
        int n = nums.length;
        int[] prefix = new int[n + 1];
        double[] best = new double[n + 1];
        for (int i = 1; i <= n; i++) {
            prefix[i] = prefix[i - 1] + nums[i - 1];
            best[i] = (double) prefix[i] / i;
        }
        for (int parts = 2; parts <= k; parts++)
            for (int i = n; i >= parts; i--)
                for (int j = parts - 1; j < i; j++)
                    best[i] = Math.max(best[i], best[j] + (double) (prefix[i] - prefix[j]) / (i - j));
        return best[n];
    }
}
