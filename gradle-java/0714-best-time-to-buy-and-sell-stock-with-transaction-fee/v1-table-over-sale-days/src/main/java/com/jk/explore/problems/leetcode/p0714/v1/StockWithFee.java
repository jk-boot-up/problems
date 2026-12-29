package com.jk.explore.problems.leetcode.p0714.v1;

import java.util.*;

public class StockWithFee {

    public int maxProfit(int[] prices, int fee) {
        int n = prices.length;
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            best[i] = best[i - 1];
            for (int j = 0; j < i; j++) best[i] = Math.max(best[i], best[j] + prices[i - 1] - prices[j] - fee);
        }
        return best[n];
    }
}
