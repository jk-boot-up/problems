package com.jk.explore.problems.leetcode.p1411.v2;

import java.util.*;

public class PaintGrid {

    private static final int MOD = 1_000_000_007;

    public int numOfWays(int n) {
        long[][] power = {{3, 2}, {2, 2}}, result = {{1, 0}, {0, 1}};
        for (int e = n - 1; e > 0; e >>= 1) {
            if ((e & 1) == 1) result = multiply(result, power);
            power = multiply(power, power);
        }
        return (int) (6 * (result[0][0] + result[0][1] + result[1][0] + result[1][1]) % MOD);
    }

    private long[][] multiply(long[][] a, long[][] b) {
        long[][] c = new long[2][2];
        for (int i = 0; i < 2; i++)
            for (int j = 0; j < 2; j++) c[i][j] = (a[i][0] * b[0][j] + a[i][1] * b[1][j]) % MOD;
        return c;
    }
}
