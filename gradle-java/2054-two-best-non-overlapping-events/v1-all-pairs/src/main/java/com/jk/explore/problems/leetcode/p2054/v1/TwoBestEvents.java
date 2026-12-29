package com.jk.explore.problems.leetcode.p2054.v1;

import java.util.*;

public class TwoBestEvents {

    public int maxTwoEvents(int[][] events) {
        int best = 0;
        for (int[] a : events) {
            best = Math.max(best, a[2]);
            for (int[] b : events) if (a[1] < b[0]) best = Math.max(best, a[2] + b[2]);
        }
        return best;
    }
}
