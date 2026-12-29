package com.jk.explore.problems.leetcode.p3494.v1;

import java.util.*;

public class BrewPotions {

    public long minTime(int[] skill, int[] mana) {
        int n = skill.length;
        long[] done = new long[n];
        for (int m : mana) {
            long t = 0;
            for (int i = 0; i < n; i++) t = Math.max(t, done[i]) + (long) skill[i] * m;
            done[n - 1] = t;
            for (int i = n - 2; i >= 0; i--) done[i] = done[i + 1] - (long) skill[i + 1] * m;
        }
        return done[n - 1];
    }
}
