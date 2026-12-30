package com.jk.explore.problems.leetcode.p0743.v1;

import java.util.Arrays;

public class NetworkDelayTime {

    public int networkDelayTime(int[][] times, int n, int k) {
        int unknown = Integer.MAX_VALUE / 2;
        int[] arrival = new int[n + 1];
        Arrays.fill(arrival, unknown);
        arrival[0] = arrival[k] = 0;
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int[] t : times) {
                if (arrival[t[0]] + t[2] >= arrival[t[1]]) continue;
                arrival[t[1]] = arrival[t[0]] + t[2];
                changed = true;
            }
        }
        int last = Arrays.stream(arrival).max().getAsInt();
        return last >= unknown ? -1 : last;
    }
}
