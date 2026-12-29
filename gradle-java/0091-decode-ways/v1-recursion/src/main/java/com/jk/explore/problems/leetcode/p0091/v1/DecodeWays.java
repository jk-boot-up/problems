package com.jk.explore.problems.leetcode.p0091.v1;

import java.util.*;

public class DecodeWays {

    public int numDecodings(String s) {
        return count(s, 0);
    }

    private int count(String s, int i) {
        if (i == s.length()) return 1;
        if (s.charAt(i) == '0') return 0;
        int ways = count(s, i + 1);
        if (i + 1 < s.length() && Integer.parseInt(s.substring(i, i + 2)) <= 26) ways += count(s, i + 2);
        return ways;
    }
}
