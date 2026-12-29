package com.jk.explore.problems.leetcode.p1043.v1;

import java.util.*;

public class PartitionForMaximumSum {

    public int maxSumAfterPartitioning(int[] arr, int k) {
        return best(arr, k, 0);
    }

    private int best(int[] arr, int k, int from) {
        int max = 0, result = 0;
        for (int to = from; to < Math.min(arr.length, from + k); to++) {
            max = Math.max(max, arr[to]);
            result = Math.max(result, max * (to - from + 1) + best(arr, k, to + 1));
        }
        return result;
    }
}
