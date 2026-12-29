package com.jk.explore.problems.leetcode.p2954.v2;

import java.util.*;

public class InfectionSequences {

    private static final long MOD = 1_000_000_007;

    public int numberOfSequence(int n, int[] sick) {
        long[] factorial = new long[n + 1], inverse = new long[n + 1];
        factorial[0] = 1;
        for (int i = 1; i <= n; i++) factorial[i] = factorial[i - 1] * i % MOD;
        inverse[n] = power(factorial[n], MOD - 2);
        for (int i = n; i > 0; i--) inverse[i - 1] = inverse[i] * i % MOD;
        long ways = factorial[n - sick.length];
        ways = ways * inverse[sick[0]] % MOD * inverse[n - 1 - sick[sick.length - 1]] % MOD;
        for (int i = 1; i < sick.length; i++) {
            int gap = sick[i] - sick[i - 1] - 1;
            if (gap > 0) ways = ways * inverse[gap] % MOD * power(2, gap - 1) % MOD;
        }
        return (int) ways;
    }

    private long power(long base, long exponent) {
        long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
}
