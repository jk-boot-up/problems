package com.jk.explore.problems.leetcode.p1572.v1;

import java.util.*;

public class MatrixDiagonalSum {

    public int diagonalSum(int[][] mat) {
        int n = mat.length, sum = 0;
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) if (r == c || r + c == n - 1) sum += mat[r][c];
        return sum;
    }
}
