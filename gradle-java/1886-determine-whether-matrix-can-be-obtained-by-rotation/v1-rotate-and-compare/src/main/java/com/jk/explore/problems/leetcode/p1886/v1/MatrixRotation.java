package com.jk.explore.problems.leetcode.p1886.v1;

import java.util.Arrays;

public class MatrixRotation {

    public boolean findRotation(int[][] mat, int[][] target) {
        int n = mat.length;
        for (int turn = 0; turn < 4; turn++) {
            if (Arrays.deepEquals(mat, target)) return true;
            int[][] rotated = new int[n][n];
            for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) rotated[c][n - 1 - r] = mat[r][c];
            mat = rotated;
        }
        return false;
    }
}
