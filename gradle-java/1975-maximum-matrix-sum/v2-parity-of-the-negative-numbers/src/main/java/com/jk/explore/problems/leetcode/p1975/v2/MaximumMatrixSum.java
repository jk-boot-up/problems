package com.jk.explore.problems.leetcode.p1975.v2;

import java.util.*;

public class MaximumMatrixSum {

    public long maxMatrixSum(int[][] matrix) {
        long sum = 0;
        int smallest = Integer.MAX_VALUE, negative = 0;
        for (int[] row : matrix) {
            for (int x : row) {
                sum += Math.abs(x);
                smallest = Math.min(smallest, Math.abs(x));
                if (x < 0) negative++;
            }
        }
        return negative % 2 == 0 ? sum : sum - 2L * smallest;
    }
}
