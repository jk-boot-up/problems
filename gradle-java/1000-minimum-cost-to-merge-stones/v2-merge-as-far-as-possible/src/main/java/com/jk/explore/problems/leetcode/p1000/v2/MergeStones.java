package com.jk.explore.problems.leetcode.p1000.v2;

import java.util.*;

public class MergeStones {

    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        if ((n - 1) % (k - 1) != 0) return -1;
        int[] prefix = new int[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + stones[i];
        int[][] cost = new int[n][n];
        for (int width = k - 1; width < n; width++) {
            for (int i = 0; i + width < n; i++) {
                int j = i + width;
                cost[i][j] = Integer.MAX_VALUE;
                for (int mid = i; mid < j; mid += k - 1) cost[i][j] = Math.min(cost[i][j], cost[i][mid] + cost[mid + 1][j]);
                if (width % (k - 1) == 0) cost[i][j] += prefix[j + 1] - prefix[i];
            }
        }
        return cost[0][n - 1];
    }
}
