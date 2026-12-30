package com.jk.explore.problems.leetcode.p1833.v1;

import java.util.Arrays;

public class IceCreamBars {

    public int maxIceCream(int[] costs, int coins) {
        int[] sorted = costs.clone();
        Arrays.sort(sorted);
        int bars = 0;
        while (bars < sorted.length && sorted[bars] <= coins) coins -= sorted[bars++];
        return bars;
    }
}
