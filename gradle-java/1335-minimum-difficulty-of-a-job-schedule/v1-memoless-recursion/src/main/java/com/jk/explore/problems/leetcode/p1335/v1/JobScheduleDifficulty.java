package com.jk.explore.problems.leetcode.p1335.v1;

import java.util.*;

public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        return jobDifficulty.length < d ? -1 : best(jobDifficulty, 0, d);
    }

    private int best(int[] jobs, int i, int d) {
        int hardest = 0, best = Integer.MAX_VALUE;
        for (int j = i; j <= jobs.length - d; j++) {
            hardest = Math.max(hardest, jobs[j]);
            if (d > 1) best = Math.min(best, hardest + best(jobs, j + 1, d - 1));
        }
        return d == 1 ? hardest : best;
    }
}
