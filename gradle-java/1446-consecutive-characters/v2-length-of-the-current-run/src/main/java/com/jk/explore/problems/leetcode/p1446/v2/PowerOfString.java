package com.jk.explore.problems.leetcode.p1446.v2;

import java.util.*;

public class PowerOfString {

    public int maxPower(String s) {
        int best = 1, run = 1;
        for (int i = 1; i < s.length(); i++) {
            run = s.charAt(i) == s.charAt(i - 1) ? run + 1 : 1;
            best = Math.max(best, run);
        }
        return best;
    }
}
