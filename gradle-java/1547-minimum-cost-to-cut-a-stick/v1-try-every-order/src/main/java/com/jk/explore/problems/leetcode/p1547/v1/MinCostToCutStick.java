package com.jk.explore.problems.leetcode.p1547.v1;

import java.util.*;

public class MinCostToCutStick {

    public int minCost(int n, int[] cuts) {
        return cut(0, n, cuts);
    }

    private int cut(int from, int to, int[] cuts) {
        int best = Integer.MAX_VALUE;
        for (int c : cuts)
            if (from < c && c < to) best = Math.min(best, cut(from, c, cuts) + cut(c, to, cuts));
        return best == Integer.MAX_VALUE ? 0 : best + to - from;
    }
}
