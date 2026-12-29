package com.jk.explore.problems.leetcode.p0304.v2;

import java.util.*;

public class NumMatrix {

    private final int[][] sums;

    public NumMatrix(int[][] matrix) {
        sums = new int[matrix.length][matrix[0].length + 1];
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++) sums[r][c + 1] = sums[r][c] + matrix[r][c];
    }

    public int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; r++) sum += sums[r][col2 + 1] - sums[r][col1];
        return sum;
    }
}
