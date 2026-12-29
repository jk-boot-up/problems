package com.jk.explore.problems.leetcode.p2939.v2;

import java.util.*;

public class MaximumXorProduct {

    public int maximumXorProduct(long a, long b, int n) {
        long p = a >> n << n, q = b >> n << n;
        for (int i = n - 1; i >= 0; i--) {
            long bit = 1L << i;
            if ((a & bit) == (b & bit)) {
                p |= bit;
                q |= bit;
            } else if (p < q) p |= bit;
            else q |= bit;
        }
        int mod = 1_000_000_007;
        return (int) (p % mod * (q % mod) % mod);
    }
}
