package com.jk.explore.problems.leetcode.p1186.v1;

import java.util.*;

public class MaximumSumOneDeletion {

    public int maximumSum(int[] arr) {
        int n = arr.length, best = arr[0];
        int[] end = arr.clone(), start = arr.clone();
        for (int i = 1; i < n; i++) {
            end[i] += Math.max(0, end[i - 1]);
            best = Math.max(best, end[i]);
        }
        for (int i = n - 2; i >= 0; i--) start[i] += Math.max(0, start[i + 1]);
        for (int i = 1; i < n - 1; i++) best = Math.max(best, end[i - 1] + start[i + 1]);
        return best;
    }
}
