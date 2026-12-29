package com.jk.explore.problems.leetcode.p0849.v2;

import java.util.*;

public class MaximizeDistance {

    public int maxDistToClosest(int[] seats) {
        int last = -1, best = 0;
        for (int i = 0; i < seats.length; i++) {
            if (seats[i] == 0) continue;
            best = last < 0 ? i : Math.max(best, (i - last) / 2);
            last = i;
        }
        return Math.max(best, seats.length - 1 - last);
    }
}
