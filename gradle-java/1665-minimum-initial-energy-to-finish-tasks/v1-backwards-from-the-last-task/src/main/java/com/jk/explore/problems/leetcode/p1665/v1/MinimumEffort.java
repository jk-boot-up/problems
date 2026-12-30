package com.jk.explore.problems.leetcode.p1665.v1;

import java.util.Arrays;
import java.util.Comparator;

public class MinimumEffort {

    public int minimumEffort(int[][] tasks) {
        int[][] order = tasks.clone();
        Arrays.sort(order, Comparator.comparingInt(t -> t[1] - t[0]));
        int need = 0;
        for (int[] t : order) need = Math.max(t[1], need + t[0]);
        return need;
    }
}
