package com.jk.explore.problems.leetcode.p0790.v1;

import java.util.*;

public class DominoTrominoTiling {

    public int numTilings(int n) {
        long mod = 1_000_000_007;
        long[] full = new long[n + 1], part = new long[n + 1];
        full[0] = full[1] = part[1] = 1;
        for (int i = 2; i <= n; i++) {
            full[i] = (full[i - 1] + full[i - 2] + 2 * part[i - 2]) % mod;
            part[i] = (full[i - 1] + part[i - 1]) % mod;
        }
        return (int) full[n];
    }
}
