package com.jk.explore.problems.leetcode.p1352.v2;

import java.util.ArrayList;
import java.util.List;

public class ProductOfNumbers {

    private final List<Integer> prefix = new ArrayList<>(List.of(1));

    public void add(int num) {
        if (num == 0) {
            prefix.clear();
            prefix.add(1);
        } else prefix.add(prefix.getLast() * num);
    }

    public int getProduct(int k) {
        int n = prefix.size();
        return k >= n ? 0 : prefix.getLast() / prefix.get(n - 1 - k);
    }
}
