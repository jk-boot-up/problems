package com.jk.explore.problems.leetcode.p2466.v1;

import java.util.*;

public class CountGoodStrings {

    private int low, high, zero, one;

    public int countGoodStrings(int low, int high, int zero, int one) {
        this.low = low;
        this.high = high;
        this.zero = zero;
        this.one = one;
        return (int) (count(0) % 1_000_000_007);
    }

    private long count(int length) {
        if (length > high) return 0;
        return (length >= low ? 1 : 0) + count(length + zero) + count(length + one);
    }
}
