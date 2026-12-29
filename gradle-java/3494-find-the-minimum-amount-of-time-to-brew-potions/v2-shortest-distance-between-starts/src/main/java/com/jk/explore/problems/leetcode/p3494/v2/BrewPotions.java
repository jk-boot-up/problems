package com.jk.explore.problems.leetcode.p3494.v2;

import java.util.*;

public class BrewPotions {

    public long minTime(int[] skill, int[] mana) {
        long start = 0, sum = 0;
        for (int s : skill) sum += s;
        for (int j = 1; j < mana.length; j++) {
            long before = 0, wait = 0;
            for (int s : skill) {
                wait = Math.max(wait, (before + s) * mana[j - 1] - before * mana[j]);
                before += s;
            }
            start += wait;
        }
        return start + sum * mana[mana.length - 1];
    }
}
