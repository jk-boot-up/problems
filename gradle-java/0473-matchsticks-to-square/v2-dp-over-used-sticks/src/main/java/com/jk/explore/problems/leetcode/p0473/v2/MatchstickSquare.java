package com.jk.explore.problems.leetcode.p0473.v2;

import java.util.Arrays;

public class MatchstickSquare {

    public boolean makesquare(int[] matchsticks) {
        int n = matchsticks.length, total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int side = total / 4;
        int[] filled = new int[1 << n];
        Arrays.fill(filled, -1);
        filled[0] = 0;
        for (int mask = 0; mask < 1 << n; mask++) {
            if (filled[mask] < 0) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) == 1 || filled[mask] + matchsticks[i] > side) continue;
                filled[mask | 1 << i] = (filled[mask] + matchsticks[i]) % side;
            }
        }
        return filled[(1 << n) - 1] == 0;
    }
}
