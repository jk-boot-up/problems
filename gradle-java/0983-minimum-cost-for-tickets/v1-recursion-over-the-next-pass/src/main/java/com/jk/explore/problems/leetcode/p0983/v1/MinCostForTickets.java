package com.jk.explore.problems.leetcode.p0983.v1;

import java.util.*;

public class MinCostForTickets {

    private static final int[] LENGTH = {1, 7, 30};

    public int mincostTickets(int[] days, int[] costs) {
        return from(days, costs, 0);
    }

    private int from(int[] days, int[] costs, int i) {
        if (i == days.length) return 0;
        int best = Integer.MAX_VALUE;
        for (int k = 0; k < 3; k++) {
            int j = i;
            while (j < days.length && days[j] < days[i] + LENGTH[k]) j++;
            best = Math.min(best, costs[k] + from(days, costs, j));
        }
        return best;
    }
}
