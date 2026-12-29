package com.jk.explore.problems.leetcode.p0867.v2;

import java.util.*;

public class TransposeMatrix {

    public int[][] transpose(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[][] out = new int[n][m];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) out[c][r] = matrix[r][c];
        return out;
    }
}
