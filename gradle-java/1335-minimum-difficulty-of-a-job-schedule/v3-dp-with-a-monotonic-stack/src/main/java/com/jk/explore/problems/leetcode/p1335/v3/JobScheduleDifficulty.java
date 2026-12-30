package com.jk.explore.problems.leetcode.p1335.v3;

import java.util.Arrays;

public class JobScheduleDifficulty {

    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.length;
        if (n < d) return -1;
        int[] best = new int[n], stack = new int[n];
        Arrays.fill(best, 1_000_000);
        for (int day = 0; day < d; day++) {
            int[] next = new int[n];
            int top = -1;
            for (int j = day; j < n; j++) {
                next[j] = (j == 0 ? 0 : best[j - 1]) + jobDifficulty[j];
                if (day > 0 && j == 0) next[j] = 1_000_000;
                while (top >= 0 && jobDifficulty[stack[top]] <= jobDifficulty[j]) {
                    int i = stack[top--];
                    next[j] = Math.min(next[j], next[i] - jobDifficulty[i] + jobDifficulty[j]);
                }
                if (top >= 0) next[j] = Math.min(next[j], next[stack[top]]);
                stack[++top] = j;
            }
            best = next;
            for (int j = 0; j < day; j++) best[j] = 1_000_000;
            if (day == 0) for (int j = 1; j < n; j++) best[j] = Math.max(best[j - 1], jobDifficulty[j]);
        }
        return best[n - 1];
    }
}
