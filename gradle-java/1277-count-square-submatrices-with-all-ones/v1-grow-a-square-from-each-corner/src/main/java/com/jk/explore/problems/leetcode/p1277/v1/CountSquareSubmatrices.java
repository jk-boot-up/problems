package com.jk.explore.problems.leetcode.p1277.v1;

import java.util.*;

public class CountSquareSubmatrices {

    public int countSquares(int[][] matrix) {
        int total = 0;
        for (int r = 0; r < matrix.length; r++)
            for (int c = 0; c < matrix[0].length; c++)
                for (int k = 0; border(matrix, r, c, k); k++) total++;
        return total;
    }

    private boolean border(int[][] a, int r, int c, int k) {
        if (r + k >= a.length || c + k >= a[0].length) return false;
        for (int i = 0; i <= k; i++) if (a[r + k][c + i] == 0 || a[r + i][c + k] == 0) return false;
        return true;
    }
}
