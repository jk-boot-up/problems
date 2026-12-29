package com.jk.explore.problems.leetcode.p1922.v2;

import java.util.*;

public class CountGoodNumbers {

    public int countGoodNumbers(long n) {
        long mod = 1_000_000_007, result = n % 2 == 0 ? 1 : 5, base = 20;
        for (long e = n / 2; e > 0; e /= 2) {
            if (e % 2 == 1) result = result * base % mod;
            base = base * base % mod;
        }
        return (int) result;
    }
}
