package com.jk.explore.problems.leetcode.p0392.v1;

import java.util.*;

public class IsSubsequence {

    public boolean isSubsequence(String s, String t) {
        return contained(s, 0, t, 0);
    }

    private boolean contained(String s, int i, String t, int j) {
        if (i == s.length()) return true;
        if (j == t.length()) return false;
        return contained(s, s.charAt(i) == t.charAt(j) ? i + 1 : i, t, j + 1);
    }
}
