package com.jk.explore.problems.leetcode.p2101.v1;

import java.util.*;

public class DetonateBombs {

    public int maximumDetonation(int[][] bombs) {
        int n = bombs.length, best = 0;
        boolean[][] reach = new boolean[n][n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                reach[i][j] = dx * dx + dy * dy <= r * r;
            }
        }
        for (int m = 0; m < n; m++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n && reach[i][m]; j++) reach[i][j] |= reach[m][j];
        for (boolean[] row : reach) {
            int count = 0;
            for (boolean b : row) if (b) count++;
            best = Math.max(best, count);
        }
        return best;
    }
}
