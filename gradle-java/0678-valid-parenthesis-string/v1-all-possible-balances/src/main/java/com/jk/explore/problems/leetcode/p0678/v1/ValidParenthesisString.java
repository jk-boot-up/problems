package com.jk.explore.problems.leetcode.p0678.v1;

import java.util.*;

public class ValidParenthesisString {

    public boolean checkValidString(String s) {
        int n = s.length();
        boolean[] possible = new boolean[n + 2];
        possible[0] = true;
        for (char c : s.toCharArray()) {
            boolean[] next = new boolean[n + 2];
            for (int open = 0; open <= n; open++) {
                if (!possible[open]) continue;
                if (c != ')') next[open + 1] = true;
                if (c != '(' && open > 0) next[open - 1] = true;
                if (c == '*') next[open] = true;
            }
            possible = next;
        }
        return possible[0];
    }
}
