package com.jk.explore.problems.leetcode.p1376.v2;

import java.util.*;

public class TimeToInform {

    public int numOfMinutes(int n, int headID, int[] manager, int[] informTime) {
        int latest = 0;
        for (int i = 0; i < n; i++) {
            int time = 0;
            for (int p = i; manager[p] >= 0; p = manager[p]) time += informTime[manager[p]];
            latest = Math.max(latest, time);
            for (int p = i; manager[p] >= 0; ) {
                int above = manager[p], timeAbove = time - informTime[above];
                informTime[p] += time;
                manager[p] = -1;
                time = timeAbove;
                p = above;
            }
        }
        return latest;
    }
}
