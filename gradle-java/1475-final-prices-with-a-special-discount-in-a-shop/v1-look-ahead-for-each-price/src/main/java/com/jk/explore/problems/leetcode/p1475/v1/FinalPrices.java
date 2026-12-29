package com.jk.explore.problems.leetcode.p1475.v1;

import java.util.*;

public class FinalPrices {

    public int[] finalPrices(int[] prices) {
        int[] out = prices.clone();
        for (int i = 0; i < prices.length; i++) {
            int j = i + 1;
            while (j < prices.length && prices[j] > prices[i]) j++;
            if (j < prices.length) out[i] -= prices[j];
        }
        return out;
    }
}
