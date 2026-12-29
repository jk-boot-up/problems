package com.jk.explore.problems.leetcode.p0887.v1;

import java.util.*;

public class SuperEggDrop {

    public int superEggDrop(int k, int n) {
        int[] moves = new int[n + 1];
        for (int f = 0; f <= n; f++) moves[f] = f; // one egg: floor by floor
        for (int e = 2; e <= k; e++) {
            int[] fewer = moves;
            moves = new int[n + 1];
            for (int f = 1; f <= n; f++) {
                int lo = 1, hi = f; // first floor where breaking is at least as bad
                while (lo < hi) {
                    int x = (lo + hi) / 2;
                    if (fewer[x - 1] >= moves[f - x]) hi = x;
                    else lo = x + 1;
                }
                int best = Math.max(fewer[lo - 1], moves[f - lo]);
                if (lo > 1) best = Math.min(best, Math.max(fewer[lo - 2], moves[f - lo + 1]));
                moves[f] = 1 + best;
            }
        }
        return moves[n];
    }
}
