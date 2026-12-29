package com.jk.explore.problems.leetcode.p2939.v1;

import java.util.*;

public class MaximumXorProduct {

    public int maximumXorProduct(long a, long b, int n) {
        java.math.BigInteger best = java.math.BigInteger.ZERO;
        for (long x = 0; x < 1L << n; x++)
            best = best.max(java.math.BigInteger.valueOf(a ^ x).multiply(java.math.BigInteger.valueOf(b ^ x)));
        return best.mod(java.math.BigInteger.valueOf(1_000_000_007)).intValue();
    }
}
