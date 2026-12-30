package com.jk.explore.problems.leetcode.p0885.v1;

import java.util.Arrays;
import java.util.Comparator;

public class SpiralWalk {

    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[][] cells = new int[rows * cols][];
        for (int i = 0; i < cells.length; i++) cells[i] = new int[]{i / cols, i % cols};
        Arrays.sort(cells, Comparator.comparingInt(p -> number(p[0] - rStart, p[1] - cStart)));
        return cells;
    }

    private int number(int dr, int dc) {
        int k = Math.max(Math.abs(dr), Math.abs(dc));
        if (k == 0) return 0;
        int inner = (2 * k - 1) * (2 * k - 1);
        if (dc == k && dr > -k) return inner + dr + k - 1;
        if (dr == k) return inner + 2 * k - 1 + k - dc;
        if (dc == -k) return inner + 4 * k - 1 + k - dr;
        return inner + 6 * k - 1 + dc + k;
    }
}
