package com.jk.explore.problems.leetcode.p0375.v1;

import java.util.*;

public class GuessNumberTwo {

    public int getMoneyAmount(int n) {
        return cost(1, n);
    }

    private int cost(int lo, int hi) {
        if (lo >= hi) return 0;
        int best = Integer.MAX_VALUE;
        for (int x = lo; x < hi; x++) best = Math.min(best, x + Math.max(cost(lo, x - 1), cost(x + 1, hi)));
        return best;
    }
}
