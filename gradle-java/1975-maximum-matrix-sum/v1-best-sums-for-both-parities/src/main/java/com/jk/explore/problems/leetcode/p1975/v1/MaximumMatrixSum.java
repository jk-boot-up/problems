package com.jk.explore.problems.leetcode.p1975.v1;

import java.util.*;

public class MaximumMatrixSum {

    public long maxMatrixSum(int[][] matrix) {
        long even = 0, odd = Long.MIN_VALUE / 2;
        for (int[] row : matrix) {
            for (int x : row) {
                long nextEven = Math.max(even + x, odd - x);
                odd = Math.max(odd + x, even - x);
                even = nextEven;
            }
        }
        return even;
    }
}
