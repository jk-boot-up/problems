package com.jk.explore.problems.leetcode.p0123.v2;

import java.util.*;

public class BestTimeToBuyAndSellStockIII {

    public int maxProfit(int[] prices) {
        int n = prices.length;
        int[] before = new int[n];
        int lowest = prices[0];
        for (int i = 1; i < n; i++) {
            lowest = Math.min(lowest, prices[i]);
            before[i] = Math.max(before[i - 1], prices[i] - lowest);
        }
        int highest = 0, after = 0, best = 0;
        for (int i = n - 1; i >= 0; i--) {
            highest = Math.max(highest, prices[i]);
            after = Math.max(after, highest - prices[i]);
            best = Math.max(best, before[i] + after);
        }
        return best;
    }
}
