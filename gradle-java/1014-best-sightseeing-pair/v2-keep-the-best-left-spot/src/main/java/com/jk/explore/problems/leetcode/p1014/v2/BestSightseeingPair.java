package com.jk.explore.problems.leetcode.p1014.v2;

import java.util.*;

public class BestSightseeingPair {

    public int maxScoreSightseeingPair(int[] values) {
        int left = values[0], best = 0;
        for (int j = 1; j < values.length; j++) {
            best = Math.max(best, left + values[j] - j);
            left = Math.max(left, values[j] + j);
        }
        return best;
    }
}
