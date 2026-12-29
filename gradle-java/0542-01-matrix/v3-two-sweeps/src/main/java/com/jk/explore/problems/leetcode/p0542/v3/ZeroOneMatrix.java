package com.jk.explore.problems.leetcode.p0542.v3;

import java.util.*;

public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length, far = m + n;
        int[][] d = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 0) continue;
                d[r][c] = far;
                if (r > 0) d[r][c] = Math.min(d[r][c], d[r - 1][c] + 1);
                if (c > 0) d[r][c] = Math.min(d[r][c], d[r][c - 1] + 1);
            }
        }
        for (int r = m - 1; r >= 0; r--) {
            for (int c = n - 1; c >= 0; c--) {
                if (r < m - 1) d[r][c] = Math.min(d[r][c], d[r + 1][c] + 1);
                if (c < n - 1) d[r][c] = Math.min(d[r][c], d[r][c + 1] + 1);
            }
        }
        return d;
    }
}
