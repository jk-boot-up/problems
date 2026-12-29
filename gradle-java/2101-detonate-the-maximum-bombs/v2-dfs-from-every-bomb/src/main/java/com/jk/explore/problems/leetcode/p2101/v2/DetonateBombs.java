package com.jk.explore.problems.leetcode.p2101.v2;

import java.util.*;

public class DetonateBombs {

    public int maximumDetonation(int[][] bombs) {
        int best = 0;
        for (int i = 0; i < bombs.length; i++) best = Math.max(best, detonate(bombs, i, new boolean[bombs.length]));
        return best;
    }

    private int detonate(int[][] bombs, int i, boolean[] gone) {
        gone[i] = true;
        int count = 1;
        for (int j = 0; j < bombs.length; j++) if (!gone[j] && reaches(bombs[i], bombs[j])) count += detonate(bombs, j, gone);
        return count;
    }

    private boolean reaches(int[] a, int[] b) {
        long dx = a[0] - b[0], dy = a[1] - b[1], r = a[2];
        return dx * dx + dy * dy <= r * r;
    }
}
