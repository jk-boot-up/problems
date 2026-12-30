package com.jk.explore.problems.leetcode.p1352.v1;

import java.util.ArrayList;
import java.util.List;

public class ProductOfNumbers {

    private final List<Integer> numbers = new ArrayList<>();

    public void add(int num) {
        numbers.add(num);
    }

    public int getProduct(int k) {
        int product = 1;
        for (int i = numbers.size() - k; i < numbers.size(); i++) product *= numbers.get(i);
        return product;
    }
}
