package com.jk.explore.problems.leetcode.p0010.v1;

import java.util.*;

public class RegularExpressionMatching {

    public boolean isMatch(String s, String p) {
        return match(s, 0, p, 0);
    }

    private boolean match(String s, int i, String p, int j) {
        if (j == p.length()) return i == s.length();
        boolean first = i < s.length() && (p.charAt(j) == '.' || p.charAt(j) == s.charAt(i));
        if (j + 1 < p.length() && p.charAt(j + 1) == '*')
            return match(s, i, p, j + 2) || first && match(s, i + 1, p, j);
        return first && match(s, i + 1, p, j + 1);
    }
}
