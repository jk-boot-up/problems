package com.jk.explore.problems.leetcode.p1277.v2;

import java.util.*;

public class CountSquareSubmatrices {

    public int countSquares(int[][] matrix) {
        int n = matrix[0].length, total = 0;
        int[] side = new int[n + 1];
        for (int[] row : matrix) {
            int diagonal = 0;
            for (int c = 1; c <= n; c++) {
                int above = side[c];
                side[c] = row[c - 1] == 0 ? 0 : 1 + Math.min(diagonal, Math.min(above, side[c - 1]));
                total += side[c];
                diagonal = above;
            }
        }
        return total;
    }
}
