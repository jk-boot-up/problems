package com.jk.explore.problems.leetcode.p0498.v2;

import java.util.*;

public class DiagonalTraverse {

    public int[] findDiagonalOrder(int[][] mat) {
        int m = mat.length, n = mat[0].length, k = 0;
        int[] out = new int[m * n];
        for (int d = 0; d < m + n - 1; d++) {
            boolean up = d % 2 == 0;
            int r = up ? Math.min(d, m - 1) : Math.max(0, d - n + 1);
            for (int c = d - r; r >= 0 && c >= 0 && r < m && c < n; r += up ? -1 : 1, c = d - r) out[k++] = mat[r][c];
        }
        return out;
    }
}
