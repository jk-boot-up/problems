package com.jk.explore.problems.leetcode.p0766.v1;

import java.util.*;

public class ToeplitzMatrix {

    public boolean isToeplitzMatrix(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        Integer[] value = new Integer[m + n - 1];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int d = r - c + n - 1;
                if (value[d] == null) value[d] = matrix[r][c];
                else if (value[d] != matrix[r][c]) return false;
            }
        }
        return true;
    }
}
