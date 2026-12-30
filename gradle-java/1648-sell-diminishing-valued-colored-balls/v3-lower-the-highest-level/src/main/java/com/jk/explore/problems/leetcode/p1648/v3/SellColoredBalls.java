package com.jk.explore.problems.leetcode.p1648.v3;

import java.util.Arrays;

public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        Arrays.sort(inventory);
        long mod = 1_000_000_007, total = 0, left = orders;
        int n = inventory.length;
        for (int i = n - 1; left > 0; i--) {
            long width = n - i, high = inventory[i], low = i > 0 ? inventory[i - 1] : 0;
            long levels = Math.min(high - low, left / width);
            long bottom = high - levels;
            total = (total + (high + bottom + 1) * levels / 2 % mod * width) % mod;
            left -= levels * width;
            if (bottom > low) { // not enough orders for another full level
                total = (total + bottom * left) % mod;
                left = 0;
            }
        }
        return (int) total;
    }
}
