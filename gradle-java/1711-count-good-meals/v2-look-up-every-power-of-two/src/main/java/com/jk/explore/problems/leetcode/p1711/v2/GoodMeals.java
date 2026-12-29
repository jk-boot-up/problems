package com.jk.explore.problems.leetcode.p1711.v2;

import java.util.*;

public class GoodMeals {

    public int countPairs(int[] deliciousness) {
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long meals = 0;
        for (int x : deliciousness) {
            for (int power = 1; power <= 1 << 21; power *= 2) meals += seen.getOrDefault(power - x, 0);
            seen.merge(x, 1, Integer::sum);
        }
        return (int) (meals % 1_000_000_007);
    }
}
