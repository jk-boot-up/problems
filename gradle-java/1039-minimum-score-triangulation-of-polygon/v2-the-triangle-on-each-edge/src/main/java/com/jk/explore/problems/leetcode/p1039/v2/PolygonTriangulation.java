package com.jk.explore.problems.leetcode.p1039.v2;

import java.util.*;

public class PolygonTriangulation {

    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] cost = new int[n][n];
        for (int i = n - 3; i >= 0; i--) {
            for (int j = i + 2; j < n; j++) {
                cost[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++)
                    cost[i][j] = Math.min(cost[i][j], cost[i][k] + cost[k][j] + values[i] * values[k] * values[j]);
            }
        }
        return cost[0][n - 1];
    }
}
