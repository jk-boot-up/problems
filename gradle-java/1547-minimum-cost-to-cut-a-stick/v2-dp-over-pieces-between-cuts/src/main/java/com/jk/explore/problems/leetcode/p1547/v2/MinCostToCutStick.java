package com.jk.explore.problems.leetcode.p1547.v2;

import java.util.Arrays;

public class MinCostToCutStick {

    public int minCost(int n, int[] cuts) {
        int m = cuts.length + 2;
        int[] at = Arrays.copyOf(cuts, m);
        at[m - 1] = n;
        Arrays.sort(at);
        int[][] cost = new int[m][m];
        for (int width = 2; width < m; width++) {
            for (int i = 0; i + width < m; i++) {
                int j = i + width;
                cost[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++)
                    cost[i][j] = Math.min(cost[i][j], cost[i][k] + cost[k][j] + at[j] - at[i]);
            }
        }
        return cost[0][m - 1];
    }
}
