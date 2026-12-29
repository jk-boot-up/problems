package com.jk.explore.problems.leetcode.p0495.v1;

import java.util.*;

public class PoisonedDuration {

    public int findPoisonedDuration(int[] timeSeries, int duration) {
        int total = 0, end = 0;
        for (int t : timeSeries) {
            total += t + duration - Math.max(end, t);
            end = t + duration;
        }
        return total;
    }
}
