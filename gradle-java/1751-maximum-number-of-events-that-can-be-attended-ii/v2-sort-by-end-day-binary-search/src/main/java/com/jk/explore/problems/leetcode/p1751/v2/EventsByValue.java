package com.jk.explore.problems.leetcode.p1751.v2;

import java.util.Arrays;
import java.util.Comparator;

public class EventsByValue {

    public int maxValue(int[][] events, int k) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[1]));
        int n = e.length;
        int[] earlier = new int[n], row = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (e[mid][1] < e[i][0]) lo = mid + 1;
                else hi = mid;
            }
            earlier[i] = lo;
        }
        for (int j = 1; j <= k; j++) {
            int[] next = new int[n + 1];
            for (int i = 0; i < n; i++) next[i + 1] = Math.max(next[i], e[i][2] + row[earlier[i]]);
            row = next;
        }
        return row[n];
    }
}
