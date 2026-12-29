package com.jk.explore.problems.leetcode.p1326.v2;

import java.util.*;

public class MinTapsToWaterGarden {

    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]);
            reach[l] = Math.max(reach[l], Math.min(n, i + ranges[i]));
        }
        int taps = 0, end = 0, farthest = 0;
        for (int i = 0; i < n; i++) {
            farthest = Math.max(farthest, reach[i]);
            if (i == end) {
                if (farthest <= i) return -1;
                taps++;
                end = farthest;
            }
        }
        return taps;
    }
}
