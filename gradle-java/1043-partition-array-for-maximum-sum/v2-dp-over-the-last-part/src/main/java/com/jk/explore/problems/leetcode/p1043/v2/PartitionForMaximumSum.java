package com.jk.explore.problems.leetcode.p1043.v2;

import java.util.*;

public class PartitionForMaximumSum {

    public int maxSumAfterPartitioning(int[] arr, int k) {
        int[] best = new int[arr.length + 1];
        for (int i = 1; i <= arr.length; i++) {
            int max = 0;
            for (int length = 1; length <= Math.min(k, i); length++) {
                max = Math.max(max, arr[i - length]);
                best[i] = Math.max(best[i], best[i - length] + max * length);
            }
        }
        return best[arr.length];
    }
}
