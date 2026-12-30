package com.jk.explore.problems.leetcode.p0054.v1;

import java.util.ArrayList;
import java.util.List;

public class SpiralMatrix {

    public List<Integer> spiralOrder(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, r = 0, c = 0, dr = 0, dc = 1;
        boolean[][] seen = new boolean[m][n];
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < m * n; i++) {
            out.add(matrix[r][c]);
            seen[r][c] = true;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == m || b == n || seen[a][b]) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return out;
    }
}
