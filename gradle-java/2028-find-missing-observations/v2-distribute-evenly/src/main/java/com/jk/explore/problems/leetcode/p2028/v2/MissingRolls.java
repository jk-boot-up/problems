package com.jk.explore.problems.leetcode.p2028.v2;

import java.util.*;

public class MissingRolls {

    public int[] missingRolls(int[] rolls, int mean, int n) {
        int missing = mean * (n + rolls.length);
        for (int r : rolls) missing -= r;
        if (missing < n || missing > 6 * n) return new int[0];
        int[] out = new int[n];
        for (int i = 0; i < n; i++) out[i] = missing / n + (i < missing % n ? 1 : 0);
        return out;
    }
}
