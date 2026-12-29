package com.jk.explore.problems.leetcode.p1648.v2;

import java.util.*;

public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        long lo = 1, hi = 1;
        for (int x : inventory) hi = Math.max(hi, x + 1L);
        while (lo < hi) {
            long mid = (lo + hi) / 2, count = 0;
            for (int x : inventory) count += Math.max(0, x - mid + 1);
            if (count <= orders) hi = mid;
            else lo = mid + 1;
        }
        long mod = 1_000_000_007, total = 0, left = orders;
        for (int x : inventory) {
            if (x < lo) continue;
            left -= x - lo + 1;
            total = (total + (x + lo) * (x - lo + 1) / 2) % mod;
        }
        return (int) ((total + left * (lo - 1)) % mod);
    }
}
