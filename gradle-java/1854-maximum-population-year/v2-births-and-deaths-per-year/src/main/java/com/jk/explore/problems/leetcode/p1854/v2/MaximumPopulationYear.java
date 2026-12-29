package com.jk.explore.problems.leetcode.p1854.v2;

import java.util.*;

public class MaximumPopulationYear {

    public int maximumPopulation(int[][] logs) {
        int[] change = new int[101];
        for (int[] p : logs) {
            change[p[0] - 1950]++;
            change[p[1] - 1950]--;
        }
        int best = 0, year = 0, alive = 0;
        for (int i = 0; i < 101; i++) {
            alive += change[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
}
