package com.jk.explore.problems.leetcode.p1888.v2;

import java.util.*;

public class AlternatingRotation {

    public int minFlips(String s) {
        int n = s.length(), wrong = 0;
        for (int i = 0; i < n; i++) if (s.charAt(i) - '0' != i % 2) wrong++;
        int best = Math.min(wrong, n - wrong);
        for (int i = 0; i < n; i++) {
            int bit = s.charAt(i) - '0';
            if (bit != i % 2) wrong--;
            if (bit != (i + n) % 2) wrong++;
            best = Math.min(best, Math.min(wrong, n - wrong));
        }
        return best;
    }
}
