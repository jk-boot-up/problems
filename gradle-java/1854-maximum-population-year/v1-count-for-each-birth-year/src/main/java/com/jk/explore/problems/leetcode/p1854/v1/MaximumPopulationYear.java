package com.jk.explore.problems.leetcode.p1854.v1;

import java.util.*;

public class MaximumPopulationYear {

    public int maximumPopulation(int[][] logs) {
        int best = 0, year = 0;
        for (int[] candidate : logs) {
            int alive = 0, y = candidate[0];
            for (int[] p : logs) if (p[0] <= y && y < p[1]) alive++;
            if (alive > best || alive == best && y < year) {
                best = alive;
                year = y;
            }
        }
        return year;
    }
}
