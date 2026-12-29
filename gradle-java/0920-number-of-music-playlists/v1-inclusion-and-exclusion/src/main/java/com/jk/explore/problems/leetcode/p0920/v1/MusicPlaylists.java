package com.jk.explore.problems.leetcode.p0920.v1;

import java.util.*;

public class MusicPlaylists {

    private static final long MOD = 1_000_000_007;

    public int numMusicPlaylists(int n, int goal, int k) {
        long[] factorial = new long[n + 1];
        factorial[0] = 1;
        for (int i = 1; i <= n; i++) factorial[i] = factorial[i - 1] * i % MOD;
        long sum = 0;
        for (int m = k + 1; m <= n; m++) {
            long term = power(m - k, goal - k) * power(factorial[n - m] * factorial[m - k] % MOD, MOD - 2) % MOD;
            sum += (n - m) % 2 == 0 ? term : MOD - term;
        }
        return (int) (sum % MOD * factorial[n] % MOD);
    }

    private long power(long base, long exponent) {
        long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
}
