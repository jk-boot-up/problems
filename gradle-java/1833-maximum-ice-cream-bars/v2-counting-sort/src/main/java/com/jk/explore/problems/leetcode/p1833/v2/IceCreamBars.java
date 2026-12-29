package com.jk.explore.problems.leetcode.p1833.v2;

import java.util.*;

public class IceCreamBars {

    public int maxIceCream(int[] costs, int coins) {
        int highest = 0, bars = 0;
        for (int c : costs) highest = Math.max(highest, c);
        int[] count = new int[highest + 1];
        for (int c : costs) count[c]++;
        for (int price = 1; price <= highest && price <= coins; price++) {
            int buy = Math.min(count[price], coins / price);
            bars += buy;
            coins -= buy * price;
        }
        return bars;
    }
}
