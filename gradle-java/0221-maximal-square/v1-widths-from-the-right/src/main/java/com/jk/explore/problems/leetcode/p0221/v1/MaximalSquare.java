package com.jk.explore.problems.leetcode.p0221.v1;

import java.util.*;

public class MaximalSquare {

    public int maximalSquare(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] width = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int h = 1; h <= r + 1; h++) {
                    narrow = Math.min(narrow, width[r - h + 1][c]);
                    if (narrow < h) break;
                    best = Math.max(best, h);
                }
            }
        }
        return best * best;
    }
}
