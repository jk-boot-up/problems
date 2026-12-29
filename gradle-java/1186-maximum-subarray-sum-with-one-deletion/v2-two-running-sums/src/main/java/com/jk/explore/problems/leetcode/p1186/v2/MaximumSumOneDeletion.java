package com.jk.explore.problems.leetcode.p1186.v2;

import java.util.*;

public class MaximumSumOneDeletion {

    public int maximumSum(int[] arr) {
        int full = arr[0], cut = arr[0], best = arr[0];
        for (int i = 1; i < arr.length; i++) {
            cut = Math.max(full, cut + arr[i]);
            full = Math.max(full, 0) + arr[i];
            best = Math.max(best, Math.max(full, cut));
        }
        return best;
    }
}
