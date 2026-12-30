package com.jk.explore.problems.leetcode.p1665.v2;

import java.util.Arrays;
import java.util.Comparator;

public class MinimumEffort {

    public int minimumEffort(int[][] tasks) {
        int[][] order = tasks.clone();
        Arrays.sort(order, Comparator.comparingInt(t -> t[0] - t[1]));
        int initial = 0, energy = 0;
        for (int[] t : order) {
            if (energy < t[1]) {
                initial += t[1] - energy;
                energy = t[1];
            }
            energy -= t[0];
        }
        return initial;
    }
}
