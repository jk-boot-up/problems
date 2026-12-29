package com.jk.explore.problems.leetcode.p1039.v1;

import java.util.*;

public class PolygonTriangulation {

    public int minScoreTriangulation(int[] values) {
        return cost(values, 0, values.length - 1);
    }

    private int cost(int[] v, int i, int j) {
        if (j - i < 2) return 0;
        int best = Integer.MAX_VALUE;
        for (int k = i + 1; k < j; k++) best = Math.min(best, cost(v, i, k) + cost(v, k, j) + v[i] * v[k] * v[j]);
        return best;
    }
}
