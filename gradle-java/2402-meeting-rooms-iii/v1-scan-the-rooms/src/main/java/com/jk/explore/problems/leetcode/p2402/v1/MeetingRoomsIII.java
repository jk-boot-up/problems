package com.jk.explore.problems.leetcode.p2402.v1;

import java.util.Arrays;
import java.util.Comparator;

public class MeetingRoomsIII {

    public int mostBooked(int n, int[][] meetings) {
        int[][] m = meetings.clone();
        Arrays.sort(m, Comparator.comparingInt(x -> x[0]));
        long[] freeAt = new long[n];
        int[] count = new int[n];
        for (int[] x : m) {
            int room = 0;
            for (int r = 0; r < n; r++) {
                if (freeAt[r] <= x[0]) {
                    room = r;
                    break;
                }
                if (freeAt[r] < freeAt[room]) room = r;
            }
            freeAt[room] = Math.max(freeAt[room], x[0]) + x[1] - x[0];
            count[room]++;
        }
        int best = 0;
        for (int i = 1; i < n; i++) if (count[i] > count[best]) best = i;
        return best;
    }
}
