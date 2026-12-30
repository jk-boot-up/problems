package com.jk.explore.problems.leetcode.p1335.v2;

import java.util.Arrays;

public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.length, none = 1_000_000;
        if (n < d) return -1;
        int[] best = new int[n + 1]; // best[j]: the first j jobs
        Arrays.fill(best, none);
        best[0] = 0;
        for (int day = 1; day <= d; day++) {
            for (int j = n; j >= 0; j--) {
                int hardest = 0, b = none;
                for (int i = j; i >= day; i--) {
                    hardest = Math.max(hardest, jobDifficulty[i - 1]);
                    b = Math.min(b, best[i - 1] + hardest);
                }
                best[j] = b;
            }
        }
        return best[n];
    }
}
