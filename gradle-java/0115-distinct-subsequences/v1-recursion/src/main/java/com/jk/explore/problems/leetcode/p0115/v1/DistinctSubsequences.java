package com.jk.explore.problems.leetcode.p0115.v1;

import java.util.*;

public class DistinctSubsequences {

    public int numDistinct(String s, String t) {
        return count(s, 0, t, 0);
    }

    private int count(String s, int i, String t, int j) {
        if (j == t.length()) return 1;
        if (s.length() - i < t.length() - j) return 0;
        int ways = count(s, i + 1, t, j);
        if (s.charAt(i) == t.charAt(j)) ways += count(s, i + 1, t, j + 1);
        return ways;
    }
}
