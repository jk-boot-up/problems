package com.jk.explore.problems.leetcode.p0032.v2;

import java.util.*;

public class LongestValidParentheses {

    public int longestValidParentheses(String s) {
        return Math.max(scan(s, 0, 1), scan(s, s.length() - 1, -1));
    }

    private int scan(String s, int from, int step) {
        int open = 0, close = 0, best = 0;
        for (int i = from; i >= 0 && i < s.length(); i += step) {
            if (s.charAt(i) == '(') open++;
            else close++;
            if (open == close) best = Math.max(best, 2 * open);
            if (step * (close - open) > 0) open = close = 0;
        }
        return best;
    }
}
