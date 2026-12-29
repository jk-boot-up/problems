package com.jk.explore.problems.leetcode.p1711.v1;

import java.util.*;

public class GoodMeals {

    public int countPairs(int[] deliciousness) {
        long meals = 0;
        for (int i = 0; i < deliciousness.length; i++) {
            for (int j = 0; j < i; j++) {
                int sum = deliciousness[i] + deliciousness[j];
                if (sum > 0 && (sum & sum - 1) == 0) meals++;
            }
        }
        return (int) (meals % 1_000_000_007);
    }
}
