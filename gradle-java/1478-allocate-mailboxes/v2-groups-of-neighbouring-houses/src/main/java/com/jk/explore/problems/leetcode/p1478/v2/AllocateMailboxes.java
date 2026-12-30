package com.jk.explore.problems.leetcode.p1478.v2;

import java.util.Arrays;

public class AllocateMailboxes {

    public int minDistance(int[] houses, int k) {
        int n = houses.length;
        int[] h = houses.clone();
        Arrays.sort(h);
        int[][] cost = new int[n][n];
        for (int i = n - 2; i >= 0; i--)
            for (int j = i + 1; j < n; j++) cost[i][j] = h[j] - h[i] + (i + 1 < j ? cost[i + 1][j - 1] : 0);
        int[] best = new int[n + 1];
        for (int j = 1; j <= n; j++) best[j] = cost[0][j - 1];
        for (int boxes = 2; boxes <= k; boxes++)
            for (int j = n; j > 0; j--)
                for (int i = 0; i < j; i++) best[j] = Math.min(best[j], best[i] + cost[i][j - 1]);
        return best[n];
    }
}
