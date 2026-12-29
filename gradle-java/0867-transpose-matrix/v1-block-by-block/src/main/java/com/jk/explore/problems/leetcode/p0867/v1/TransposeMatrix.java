package com.jk.explore.problems.leetcode.p0867.v1;

import java.util.*;

public class TransposeMatrix {

    public int[][] transpose(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, block = 32;
        int[][] out = new int[n][m];
        for (int top = 0; top < m; top += block)
            for (int left = 0; left < n; left += block)
                for (int r = top; r < Math.min(m, top + block); r++)
                    for (int c = left; c < Math.min(n, left + block); c++) out[c][r] = matrix[r][c];
        return out;
    }
}
