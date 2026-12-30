package com.jk.explore.problems.leetcode.p2054.v2;

import java.util.Arrays;
import java.util.Comparator;

public class TwoBestEvents {

    public int maxTwoEvents(int[][] events) {
        int[][] byStart = events.clone(), byEnd = events.clone();
        Arrays.sort(byStart, Comparator.comparingInt(e -> e[0]));
        Arrays.sort(byEnd, Comparator.comparingInt(e -> e[1]));
        int best = 0, finished = 0, next = 0;
        for (int[] e : byStart) {
            while (byEnd[next][1] < e[0]) finished = Math.max(finished, byEnd[next++][2]);
            best = Math.max(best, finished + e[2]);
        }
        return best;
    }
}
