package com.jk.explore.problems.leetcode.p1383.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class MaxTeamPerformance {

    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        long best = 0;
        for (int i = 0; i < n; i++) {
            List<Integer> speeds = new ArrayList<>();
            for (int j = 0; j < n; j++) if (efficiency[j] >= efficiency[i]) speeds.add(speed[j]);
            speeds.sort(Comparator.reverseOrder());
            long sum = 0;
            for (int j = 0; j < Math.min(k, speeds.size()); j++) sum += speeds.get(j);
            best = Math.max(best, sum * efficiency[i]);
        }
        return (int) (best % 1_000_000_007);
    }
}
