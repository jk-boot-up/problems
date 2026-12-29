package com.jk.explore.problems.leetcode.p0329.v1;

import java.util.*;

public class LongestIncreasingPath {

    public int longestIncreasingPath(int[][] matrix) {
        int best = 0;
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) best = Math.max(best, longest(matrix, r, c, Long.MIN_VALUE));
        return best;
    }

    private int longest(int[][] matrix, int r, int c, long previous) {
        if (r < 0 || c < 0 || r == matrix.length || c == matrix[0].length || matrix[r][c] <= previous) return 0;
        int value = matrix[r][c];
        int vertical = Math.max(longest(matrix, r - 1, c, value), longest(matrix, r + 1, c, value));
        int horizontal = Math.max(longest(matrix, r, c - 1, value), longest(matrix, r, c + 1, value));
        return 1 + Math.max(vertical, horizontal);
    }
}
