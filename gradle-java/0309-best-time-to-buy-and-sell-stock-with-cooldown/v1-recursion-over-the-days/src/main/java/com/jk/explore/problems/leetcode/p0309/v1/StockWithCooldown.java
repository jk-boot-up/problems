package com.jk.explore.problems.leetcode.p0309.v1;

import java.util.*;

public class StockWithCooldown {

    public int maxProfit(int[] prices) {
        return best(prices, 0, false);
    }

    private int best(int[] prices, int day, boolean share) {
        if (day >= prices.length) return 0;
        int wait = best(prices, day + 1, share);
        int trade = share ? prices[day] + best(prices, day + 2, false) : -prices[day] + best(prices, day + 1, true);
        return Math.max(wait, trade);
    }
}
