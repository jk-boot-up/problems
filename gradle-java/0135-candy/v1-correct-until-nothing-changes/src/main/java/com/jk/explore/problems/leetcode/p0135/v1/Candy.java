package com.jk.explore.problems.leetcode.p0135.v1;

import java.util.Arrays;

public class Candy {

    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] candies = new int[n];
        Arrays.fill(candies, 1);
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < n; i++) {
                int need = 1;
                if (i > 0 && ratings[i] > ratings[i - 1]) need = candies[i - 1] + 1;
                if (i + 1 < n && ratings[i] > ratings[i + 1]) need = Math.max(need, candies[i + 1] + 1);
                if (candies[i] < need) {
                    candies[i] = need;
                    changed = true;
                }
            }
        }
        return Arrays.stream(candies).sum();
    }
}
