package com.jk.explore.problems.leetcode.p1928.v1;

import java.util.Arrays;

public class MinCostInTime {

    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.length, none = 1_000_000_000, best = none;
        int[][] cost = new int[maxTime + 1][n];
        for (int[] row : cost) Arrays.fill(row, none);
        cost[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; t++) {
            for (int[] e : edges) {
                if (e[2] > t) continue;
                int[] before = cost[t - e[2]];
                cost[t][e[1]] = Math.min(cost[t][e[1]], before[e[0]] + passingFees[e[1]]);
                cost[t][e[0]] = Math.min(cost[t][e[0]], before[e[1]] + passingFees[e[0]]);
            }
            best = Math.min(best, cost[t][n - 1]);
        }
        return best >= none ? -1 : best;
    }
}
