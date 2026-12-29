package com.jk.explore.problems.leetcode.p2954.v1;

import java.util.*;

public class InfectionSequences {

    public int numberOfSequence(int n, int[] sick) {
        int mod = 1_000_000_007, row = 0;
        long[] choose = new long[n + 1];
        choose[0] = 1;
        long ways = 1;
        for (int i = 0; i <= sick.length; i++) {
            int from = i == 0 ? 0 : sick[i - 1] + 1, to = i == sick.length ? n : sick[i], gap = to - from;
            for (int target = row + gap; row < target; row++)
                for (int j = row + 1; j > 0; j--) choose[j] = (choose[j] + choose[j - 1]) % mod;
            ways = ways * choose[gap] % mod;
            if (i > 0 && i < sick.length)
                for (int k = 1; k < gap; k++) ways = ways * 2 % mod;
        }
        return (int) ways;
    }
}
