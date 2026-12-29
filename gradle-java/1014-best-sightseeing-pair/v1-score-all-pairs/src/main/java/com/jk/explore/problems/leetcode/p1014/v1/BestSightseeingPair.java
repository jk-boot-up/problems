package com.jk.explore.problems.leetcode.p1014.v1;

import java.util.*;

public class BestSightseeingPair {

    public int maxScoreSightseeingPair(int[] values) {
        int best = 0;
        for (int i = 0; i < values.length; i++)
            for (int j = i + 1; j < values.length; j++) best = Math.max(best, values[i] + values[j] + i - j);
        return best;
    }
}
