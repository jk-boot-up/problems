package com.jk.explore.problems.leetcode.p0059.v1;

import java.util.*;

public class SpiralMatrixII {

    public int[][] generateMatrix(int n) {
        int[][] matrix = new int[n][n];
        int r = 0, c = 0, dr = 0, dc = 1;
        for (int value = 1; value <= n * n; value++) {
            matrix[r][c] = value;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == n || b == n || matrix[a][b] != 0) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return matrix;
    }
}
