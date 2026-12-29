package com.jk.explore.problems.leetcode.p1446.v1;

import java.util.*;

public class PowerOfString {

    public int maxPower(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int j = i;
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
