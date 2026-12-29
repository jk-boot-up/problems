package com.jk.explore.problems.leetcode.p2438.v2;

import java.util.*;

public class PowerRangeProducts {

    public int[] productQueries(int n, int[][] queries) {
        int[] prefix = new int[Integer.bitCount(n) + 1], power = new int[436];
        int count = 0;
        for (int bit = 0; bit < 30; bit++) {
            if ((n >> bit & 1) == 0) continue;
            prefix[count + 1] = prefix[count] + bit;
            count++;
        }
        power[0] = 1;
        for (int i = 1; i < power.length; i++) power[i] = 2 * power[i - 1] % 1_000_000_007;
        int[] out = new int[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = power[prefix[queries[i][1] + 1] - prefix[queries[i][0]]];
        return out;
    }
}
