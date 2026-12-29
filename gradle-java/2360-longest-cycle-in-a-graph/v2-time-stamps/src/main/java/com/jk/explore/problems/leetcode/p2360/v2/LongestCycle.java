package com.jk.explore.problems.leetcode.p2360.v2;

import java.util.*;

public class LongestCycle {

    public int longestCycle(int[] edges) {
        int[] time = new int[edges.length];
        int clock = 1, best = -1;
        for (int i = 0; i < edges.length; i++) {
            int start = clock, at = i;
            while (at != -1 && time[at] == 0) {
                time[at] = clock++;
                at = edges[at];
            }
            if (at != -1 && time[at] >= start) best = Math.max(best, clock - time[at]);
        }
        return best;
    }
}
