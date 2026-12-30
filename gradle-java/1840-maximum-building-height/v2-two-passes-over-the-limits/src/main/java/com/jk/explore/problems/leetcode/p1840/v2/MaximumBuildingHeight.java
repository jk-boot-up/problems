package com.jk.explore.problems.leetcode.p1840.v2;

import java.util.Arrays;
import java.util.Comparator;

public class MaximumBuildingHeight {

    public int maxBuilding(int n, int[][] restrictions) {
        int r = restrictions.length + 1;
        int[][] limit = new int[r][];
        limit[0] = new int[]{1, 0};
        for (int i = 1; i < r; i++) limit[i] = restrictions[i - 1].clone();
        Arrays.sort(limit, Comparator.comparingInt(x -> x[0]));
        for (int i = 1; i < r; i++) limit[i][1] = Math.min(limit[i][1], limit[i - 1][1] + limit[i][0] - limit[i - 1][0]);
        int best = limit[r - 1][1] + n - limit[r - 1][0];
        for (int i = r - 2; i >= 0; i--) {
            int distance = limit[i + 1][0] - limit[i][0];
            limit[i][1] = Math.min(limit[i][1], limit[i + 1][1] + distance);
            best = Math.max(best, (limit[i][1] + limit[i + 1][1] + distance) / 2);
        }
        return best;
    }
}
