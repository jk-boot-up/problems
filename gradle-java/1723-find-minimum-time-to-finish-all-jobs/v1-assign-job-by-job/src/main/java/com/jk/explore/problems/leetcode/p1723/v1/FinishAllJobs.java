package com.jk.explore.problems.leetcode.p1723.v1;

import java.util.Arrays;

public class FinishAllJobs {

    private int best;

    public int minimumTimeRequired(int[] jobs, int k) {
        int[] sorted = jobs.clone();
        Arrays.sort(sorted);
        best = Integer.MAX_VALUE;
        assign(sorted, sorted.length - 1, new int[k], 0);
        return best;
    }

    private void assign(int[] jobs, int i, int[] time, int max) {
        if (max >= best) return;
        if (i < 0) {
            best = max;
            return;
        }
        for (int w = 0; w < time.length; w++) {
            boolean sameAsBefore = false;
            for (int p = 0; p < w; p++) sameAsBefore |= time[p] == time[w];
            if (sameAsBefore) continue;
            time[w] += jobs[i];
            assign(jobs, i - 1, time, Math.max(max, time[w]));
            time[w] -= jobs[i];
        }
    }
}
