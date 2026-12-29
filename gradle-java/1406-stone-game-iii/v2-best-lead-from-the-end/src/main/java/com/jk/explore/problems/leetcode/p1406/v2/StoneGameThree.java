package com.jk.explore.problems.leetcode.p1406.v2;

import java.util.*;

public class StoneGameThree {

    public String stoneGameIII(int[] stoneValue) {
        int[] lead = new int[4]; // lead[j % 4] for the next three positions
        for (int i = stoneValue.length - 1; i >= 0; i--) {
            int best = Integer.MIN_VALUE, taken = 0;
            for (int j = i; j < Math.min(i + 3, stoneValue.length); j++) {
                taken += stoneValue[j];
                int rest = j + 1 == stoneValue.length ? 0 : lead[(j + 1) % 4];
                best = Math.max(best, taken - rest);
            }
            lead[i % 4] = best;
        }
        return lead[0] > 0 ? "Alice" : lead[0] < 0 ? "Bob" : "Tie";
    }
}
