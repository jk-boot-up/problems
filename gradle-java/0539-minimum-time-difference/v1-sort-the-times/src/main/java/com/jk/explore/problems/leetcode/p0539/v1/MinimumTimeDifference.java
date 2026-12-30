package com.jk.explore.problems.leetcode.p0539.v1;

import java.util.Arrays;
import java.util.List;

public class MinimumTimeDifference {

    public int findMinDifference(List<String> timePoints) {
        int n = timePoints.size();
        int[] minutes = new int[n];
        for (int i = 0; i < n; i++) {
            String[] t = timePoints.get(i).split(":");
            minutes[i] = 60 * Integer.parseInt(t[0]) + Integer.parseInt(t[1]);
        }
        Arrays.sort(minutes);
        int best = minutes[0] + 1440 - minutes[n - 1];
        for (int i = 1; i < n; i++) best = Math.min(best, minutes[i] - minutes[i - 1]);
        return best;
    }
}
