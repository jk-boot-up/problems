package com.jk.explore.problems.leetcode.p2028.v1;

import java.util.*;

public class MissingRolls {

    public int[] missingRolls(int[] rolls, int mean, int n) {
        int missing = mean * (n + rolls.length);
        for (int r : rolls) missing -= r;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = Math.min(6, missing - (n - 1 - i));
            if (out[i] < 1) return new int[0];
            missing -= out[i];
        }
        return missing == 0 ? out : new int[0];
    }
}
