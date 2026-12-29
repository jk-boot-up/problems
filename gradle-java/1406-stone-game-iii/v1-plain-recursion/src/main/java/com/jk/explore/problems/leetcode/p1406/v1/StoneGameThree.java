package com.jk.explore.problems.leetcode.p1406.v1;

import java.util.*;

public class StoneGameThree {

    public String stoneGameIII(int[] stoneValue) {
        int lead = lead(stoneValue, 0);
        return lead > 0 ? "Alice" : lead < 0 ? "Bob" : "Tie";
    }

    private int lead(int[] v, int i) {
        if (i == v.length) return 0;
        int best = Integer.MIN_VALUE, taken = 0;
        for (int j = i; j < Math.min(i + 3, v.length); j++) {
            taken += v[j];
            best = Math.max(best, taken - lead(v, j + 1));
        }
        return best;
    }
}
