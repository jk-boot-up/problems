package com.jk.explore.problems.leetcode.p2360.v1;

import java.util.*;

public class LongestCycle {

    public int longestCycle(int[] edges) {
        int n = edges.length, best = -1;
        int[] in = new int[n];
        for (int to : edges) if (to >= 0) in[to]++;
        for (int i = 0; i < n; i++) {
            for (int at = i; at >= 0 && in[at] == 0; at = edges[at]) {
                in[at] = -1; // removed
                if (edges[at] < 0) break;
                in[edges[at]]--;
            }
        }
        for (int i = 0; i < n; i++) {
            int length = 0;
            for (int at = i; in[at] > 0; at = edges[at]) {
                in[at] = -1;
                length++;
            }
            if (length > 0) best = Math.max(best, length);
        }
        return best;
    }
}
