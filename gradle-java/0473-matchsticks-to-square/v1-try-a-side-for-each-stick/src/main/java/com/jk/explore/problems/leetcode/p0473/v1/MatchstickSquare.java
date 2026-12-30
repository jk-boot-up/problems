package com.jk.explore.problems.leetcode.p0473.v1;

import java.util.Arrays;

public class MatchstickSquare {

    public boolean makesquare(int[] matchsticks) {
        int total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int[] sorted = matchsticks.clone();
        Arrays.sort(sorted);
        return place(sorted, sorted.length - 1, new int[4], total / 4);
    }

    private boolean place(int[] sticks, int i, int[] sides, int length) {
        if (i < 0) return true; // the total fits, so all sides are full
        for (int s = 0; s < 4; s++) {
            boolean sameAsBefore = false;
            for (int p = 0; p < s; p++) sameAsBefore |= sides[p] == sides[s];
            if (sameAsBefore || sides[s] + sticks[i] > length) continue;
            sides[s] += sticks[i];
            if (place(sticks, i - 1, sides, length)) return true;
            sides[s] -= sticks[i];
        }
        return false;
    }
}
