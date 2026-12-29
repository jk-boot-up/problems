package com.jk.explore.problems.leetcode.p1931.v1;

import java.util.*;

public class PaintGridThreeColors {

    public int colorTheGrid(int m, int n) {
        int size = (int) Math.pow(3, m), mod = 1_000_000_007;
        long[] ways = new long[size]; // index: last m colours in base 3, newest digit last
        ways[0] = 1;
        for (int cell = 0; cell < m * n; cell++) {
            long[] next = new long[size];
            for (int p = 0; p < size; p++) {
                if (ways[p] == 0) continue;
                int above = p % 3, left = p / (size / 3);
                for (int color = 0; color < 3; color++) {
                    if (cell % m > 0 && color == above || cell >= m && color == left) continue;
                    int q = p % (size / 3) * 3 + color;
                    next[q] = (next[q] + ways[p]) % mod;
                }
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % mod);
    }
}
