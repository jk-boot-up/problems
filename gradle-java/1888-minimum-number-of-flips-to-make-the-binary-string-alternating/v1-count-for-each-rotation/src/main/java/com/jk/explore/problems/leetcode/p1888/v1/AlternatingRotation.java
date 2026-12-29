package com.jk.explore.problems.leetcode.p1888.v1;

import java.util.*;

public class AlternatingRotation {

    public int minFlips(String s) {
        int n = s.length(), best = n;
        for (int r = 0; r < n; r++) {
            int wrong = 0;
            for (int i = 0; i < n; i++) if (s.charAt((r + i) % n) - '0' != i % 2) wrong++;
            best = Math.min(best, Math.min(wrong, n - wrong));
        }
        return best;
    }
}
