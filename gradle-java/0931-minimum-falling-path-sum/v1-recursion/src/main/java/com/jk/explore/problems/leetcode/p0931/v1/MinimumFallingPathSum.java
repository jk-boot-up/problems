package com.jk.explore.problems.leetcode.p0931.v1;

import java.util.*;

public class MinimumFallingPathSum {

    public int minFallingPathSum(int[][] matrix) {
        int best = Integer.MAX_VALUE;
        for (int c = 0; c < matrix.length; c++) best = Math.min(best, fall(matrix, 0, c));
        return best;
    }

    private int fall(int[][] m, int r, int c) {
        if (r == m.length) return 0;
        int below = Integer.MAX_VALUE;
        for (int next = Math.max(0, c - 1); next <= Math.min(m.length - 1, c + 1); next++) below = Math.min(below, fall(m, r + 1, next));
        return m[r][c] + below;
    }
}
