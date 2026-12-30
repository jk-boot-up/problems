package com.jk.explore.problems.leetcode.p1029.v1;

import java.util.Arrays;

public class TwoCityScheduling {

    public int twoCitySchedCost(int[][] costs) {
        int half = costs.length / 2, far = Integer.MAX_VALUE / 2;
        int[] best = new int[half + 1];
        Arrays.fill(best, far);
        best[0] = 0;
        for (int i = 0; i < costs.length; i++) {
            for (int a = Math.min(half, i + 1); a >= 0; a--) {
                int toB = i - a < half ? best[a] + costs[i][1] : far;
                int toA = a > 0 ? best[a - 1] + costs[i][0] : far;
                best[a] = Math.min(far, Math.min(toA, toB));
            }
        }
        return best[half];
    }
}
