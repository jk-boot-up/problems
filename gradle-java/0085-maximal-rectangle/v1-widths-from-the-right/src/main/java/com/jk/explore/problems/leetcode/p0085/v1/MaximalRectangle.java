package com.jk.explore.problems.leetcode.p0085.v1;

import java.util.*;

public class MaximalRectangle {

    public int maximalRectangle(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] width = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int top = r; top >= 0 && width[top][c] > 0; top--) {
                    narrow = Math.min(narrow, width[top][c]);
                    best = Math.max(best, narrow * (r - top + 1));
                }
            }
        }
        return best;
    }
}
