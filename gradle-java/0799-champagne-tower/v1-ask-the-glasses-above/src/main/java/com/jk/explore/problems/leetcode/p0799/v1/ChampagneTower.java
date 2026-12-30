package com.jk.explore.problems.leetcode.p0799.v1;

import java.util.Arrays;

public class ChampagneTower {

    private double[][] memo;
    private int poured;

    public double champagneTower(int poured, int query_row, int query_glass) {
        this.poured = poured;
        memo = new double[query_row + 1][query_row + 1];
        for (double[] row : memo) Arrays.fill(row, -1);
        return Math.min(1, amount(query_row, query_glass));
    }

    private double amount(int row, int glass) {
        if (glass < 0 || glass > row) return 0;
        if (row == 0) return poured;
        if (memo[row][glass] < 0) {
            double left = Math.max(0, amount(row - 1, glass - 1) - 1), right = Math.max(0, amount(row - 1, glass) - 1);
            memo[row][glass] = (left + right) / 2;
        }
        return memo[row][glass];
    }
}
