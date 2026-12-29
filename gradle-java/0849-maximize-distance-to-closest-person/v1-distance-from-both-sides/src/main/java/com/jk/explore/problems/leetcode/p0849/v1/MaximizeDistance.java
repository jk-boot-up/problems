package com.jk.explore.problems.leetcode.p0849.v1;

import java.util.*;

public class MaximizeDistance {

    public int maxDistToClosest(int[] seats) {
        int n = seats.length, best = 0;
        int[] left = new int[n], right = new int[n];
        for (int i = 0; i < n; i++) left[i] = seats[i] == 1 ? 0 : i == 0 ? n : left[i - 1] + 1;
        for (int i = n - 1; i >= 0; i--) right[i] = seats[i] == 1 ? 0 : i == n - 1 ? n : right[i + 1] + 1;
        for (int i = 0; i < n; i++) best = Math.max(best, Math.min(left[i], right[i]));
        return best;
    }
}
