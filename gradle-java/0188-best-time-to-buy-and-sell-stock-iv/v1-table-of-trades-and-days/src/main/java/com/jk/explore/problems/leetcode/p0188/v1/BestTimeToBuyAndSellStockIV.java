package com.jk.explore.problems.leetcode.p0188.v1;

import java.util.*;

public class BestTimeToBuyAndSellStockIV {

    public int maxProfit(int k, int[] prices) {
        int n = prices.length;
        int trades = Math.min(k, n / 2);
        int[][] best = new int[trades + 1][n];
        for (int t = 1; t <= trades; t++) {
            int bought = -prices[0];
            for (int day = 1; day < n; day++) {
                best[t][day] = Math.max(best[t][day - 1], bought + prices[day]);
                bought = Math.max(bought, best[t - 1][day] - prices[day]);
            }
        }
        return n == 0 ? 0 : best[trades][n - 1];
    }
}
