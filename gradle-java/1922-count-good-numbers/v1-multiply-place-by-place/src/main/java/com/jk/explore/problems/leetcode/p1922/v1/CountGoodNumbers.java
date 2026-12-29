package com.jk.explore.problems.leetcode.p1922.v1;

import java.util.*;

public class CountGoodNumbers {

    public int countGoodNumbers(long n) {
        long result = 1;
        for (long i = 0; i < n; i++) result = result * (i % 2 == 0 ? 5 : 4) % 1_000_000_007;
        return (int) result;
    }
}
