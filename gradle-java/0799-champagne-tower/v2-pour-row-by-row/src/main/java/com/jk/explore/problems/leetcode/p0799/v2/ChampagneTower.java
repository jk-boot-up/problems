package com.jk.explore.problems.leetcode.p0799.v2;

import java.util.*;

public class ChampagneTower {

    public double champagneTower(int poured, int query_row, int query_glass) {
        double[] row = new double[query_row + 2];
        row[0] = poured;
        for (int r = 0; r < query_row; r++) {
            for (int g = r; g >= 0; g--) {
                double half = Math.max(0, (row[g] - 1) / 2);
                row[g + 1] += half;
                row[g] = half;
            }
        }
        return Math.min(1, row[query_glass]);
    }
}
