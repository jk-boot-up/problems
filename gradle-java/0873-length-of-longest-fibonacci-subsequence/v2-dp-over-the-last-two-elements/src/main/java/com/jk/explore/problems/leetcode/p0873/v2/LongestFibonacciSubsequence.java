package com.jk.explore.problems.leetcode.p0873.v2;

import java.util.*;

public class LongestFibonacciSubsequence {

    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.length, best = 0;
        int[][] length = new int[n][n];
        for (int k = 2; k < n; k++) {
            for (int i = 0, j = k - 1; i < j; ) {
                int sum = arr[i] + arr[j];
                if (sum < arr[k]) i++;
                else if (sum > arr[k]) j--;
                else {
                    length[j][k] = Math.max(2, length[i][j]) + 1;
                    best = Math.max(best, length[j][k]);
                    i++;
                    j--;
                }
            }
        }
        return best;
    }
}
