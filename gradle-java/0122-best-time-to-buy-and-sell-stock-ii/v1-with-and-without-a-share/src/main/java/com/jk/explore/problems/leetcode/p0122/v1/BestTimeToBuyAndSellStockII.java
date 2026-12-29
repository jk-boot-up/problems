package com.jk.explore.problems.leetcode.p0122.v1;

import java.util.*;

public class BestTimeToBuyAndSellStockII {

    public int maxProfit(int[] prices) {
        int cash = 0, share = -prices[0];
        for (int price : prices) {
            cash = Math.max(cash, share + price);
            share = Math.max(share, cash - price);
        }
        return cash;
    }
}
