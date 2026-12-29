package com.jk.explore.problems.leetcode.p3418.v1;

import java.util.*;

public class RobotMoney {

    private int[][] coins;
    private Integer[][][] memo;

    public int maximumAmount(int[][] coins) {
        this.coins = coins;
        memo = new Integer[coins.length][coins[0].length][3];
        return profit(0, 0, 2);
    }

    private int profit(int r, int c, int left) {
        int m = coins.length, n = coins[0].length;
        if (r == m || c == n) return Integer.MIN_VALUE / 2;
        if (memo[r][c][left] != null) return memo[r][c][left];
        boolean goal = r == m - 1 && c == n - 1;
        int best = coins[r][c] + (goal ? 0 : Math.max(profit(r + 1, c, left), profit(r, c + 1, left)));
        if (coins[r][c] < 0 && left > 0)
            best = Math.max(best, goal ? 0 : Math.max(profit(r + 1, c, left - 1), profit(r, c + 1, left - 1)));
        return memo[r][c][left] = best;
    }
}
