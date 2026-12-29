package com.jk.explore.problems.leetcode.p1081.v1;

import java.util.*;

public class SmallestDistinctSubsequence {

    private String best;

    public String smallestSubsequence(String s) {
        best = null;
        choose(s, 0, "", (int) s.chars().distinct().count());
        return best;
    }

    private void choose(String s, int i, String taken, int need) {
        if (taken.length() == need) {
            if (best == null || taken.compareTo(best) < 0) best = taken;
            return;
        }
        if (i == s.length()) return;
        if (taken.indexOf(s.charAt(i)) < 0) choose(s, i + 1, taken + s.charAt(i), need);
        choose(s, i + 1, taken, need);
    }
}
