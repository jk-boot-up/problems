package com.jk.explore.problems.leetcode.p1834.v1;

import java.util.*;

public class SingleThreadedCpu {

    public int[] getOrder(int[][] tasks) {
        int n = tasks.length;
        int[] order = new int[n];
        boolean[] done = new boolean[n];
        long time = 0;
        for (int k = 0; k < n; ) {
            int best = -1, earliest = Integer.MAX_VALUE;
            for (int i = 0; i < n; i++) {
                if (done[i]) continue;
                earliest = Math.min(earliest, tasks[i][0]);
                if (tasks[i][0] <= time && (best < 0 || tasks[i][1] < tasks[best][1])) best = i;
            }
            if (best < 0) {
                time = earliest;
                continue;
            }
            done[best] = true;
            order[k++] = best;
            time += tasks[best][1];
        }
        return order;
    }
}
