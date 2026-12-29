package com.jk.explore.problems.leetcode.p0440.v2;

import java.util.*;

public class KthLexicographical {

    public int findKthNumber(int n, int k) {
        long x = 1;
        int steps = k - 1;
        while (steps > 0) {
            long count = 0;
            for (long from = x, to = x + 1; from <= n; from *= 10, to *= 10) count += Math.min(n + 1L, to) - from;
            if (count <= steps) {
                steps -= (int) count;
                x++;
            } else {
                steps--;
                x *= 10;
            }
        }
        return (int) x;
    }
}
