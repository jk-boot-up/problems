package com.jk.explore.problems.leetcode.p1882.v1;

import java.util.*;

public class ProcessTasks {

    public int[] assignTasks(int[] servers, int[] tasks) {
        int n = servers.length;
        long[] freeAt = new long[n];
        int[] answer = new int[tasks.length];
        long time = 0;
        for (int j = 0; j < tasks.length; j++) {
            long earliest = Long.MAX_VALUE;
            for (long f : freeAt) earliest = Math.min(earliest, f);
            time = Math.max(Math.max(time, j), earliest);
            int best = -1;
            for (int i = 0; i < n; i++)
                if (freeAt[i] <= time && (best < 0 || servers[i] < servers[best])) best = i;
            answer[j] = best;
            freeAt[best] = time + tasks[j];
        }
        return answer;
    }
}
