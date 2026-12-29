package com.jk.explore.problems.leetcode.p3345.v1;

import java.util.*;

public class DivisibleDigitProduct {

    public int smallestNumber(int n, int t) {
        while (product(n) % t != 0) n++;
        return n;
    }

    private int product(int x) {
        int product = 1;
        for (; x > 0; x /= 10) product *= x % 10;
        return product;
    }
}
