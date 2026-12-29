package com.jk.explore.problems.leetcode.p0826.v2;

import java.util.*;

public class MostProfitAssignment {

    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int max = 0;
        for (int w : worker) max = Math.max(max, w);
        int[] best = new int[max + 1];
        for (int i = 0; i < profit.length; i++)
            if (difficulty[i] <= max) best[difficulty[i]] = Math.max(best[difficulty[i]], profit[i]);
        for (int d = 1; d <= max; d++) best[d] = Math.max(best[d], best[d - 1]);
        int total = 0;
        for (int w : worker) total += best[w];
        return total;
    }
}
