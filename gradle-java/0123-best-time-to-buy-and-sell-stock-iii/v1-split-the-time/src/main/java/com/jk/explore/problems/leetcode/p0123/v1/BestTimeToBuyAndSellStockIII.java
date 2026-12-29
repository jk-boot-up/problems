package com.jk.explore.problems.leetcode.p0123.v1;

import java.util.*;

public class BestTimeToBuyAndSellStockIII {

    public int maxProfit(int[] prices) {
        int best = 0;
        for (int split = 0; split < prices.length; split++)
            best = Math.max(best, single(prices, 0, split) + single(prices, split, prices.length - 1));
        return best;
    }

    private int single(int[] prices, int from, int to) {
        int lowest = prices[from], profit = 0;
        for (int i = from; i <= to; i++) {
            lowest = Math.min(lowest, prices[i]);
            profit = Math.max(profit, prices[i] - lowest);
        }
        return profit;
    }
}
