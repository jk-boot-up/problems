package com.jk.explore.problems.leetcode.p0826.v1;

import java.util.Arrays;
import java.util.Comparator;

public class MostProfitAssignment {

    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int n = profit.length, total = 0, best = 0, next = 0;
        int[][] jobs = new int[n][];
        for (int i = 0; i < n; i++) jobs[i] = new int[]{difficulty[i], profit[i]};
        Arrays.sort(jobs, Comparator.comparingInt(j -> j[0]));
        int[] abilities = worker.clone();
        Arrays.sort(abilities);
        for (int w : abilities) {
            while (next < n && jobs[next][0] <= w) best = Math.max(best, jobs[next++][1]);
            total += best;
        }
        return total;
    }
}
