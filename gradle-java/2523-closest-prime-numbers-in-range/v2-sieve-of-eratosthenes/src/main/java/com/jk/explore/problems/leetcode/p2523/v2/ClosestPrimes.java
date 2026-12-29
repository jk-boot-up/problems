package com.jk.explore.problems.leetcode.p2523.v2;

import java.util.*;

public class ClosestPrimes {

    public int[] closestPrimes(int left, int right) {
        boolean[] composite = new boolean[right + 1];
        for (int p = 2; p * p <= right; p++)
            if (!composite[p]) for (int m = p * p; m <= right; m += p) composite[m] = true;
        int[] best = {-1, -1};
        int last = -1;
        for (int x = Math.max(2, left); x <= right; x++) {
            if (composite[x]) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = new int[]{last, x};
            last = x;
        }
        return best;
    }
}
