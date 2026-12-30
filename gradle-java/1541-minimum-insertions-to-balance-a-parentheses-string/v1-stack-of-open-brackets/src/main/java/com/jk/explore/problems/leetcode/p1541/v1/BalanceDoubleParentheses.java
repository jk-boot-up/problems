package com.jk.explore.problems.leetcode.p1541.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class BalanceDoubleParentheses {

    public int minInsertions(String s) {
        Deque<Character> open = new ArrayDeque<>();
        int inserted = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') {
                open.push('(');
                continue;
            }
            if (i + 1 < s.length() && s.charAt(i + 1) == ')') i++;
            else inserted++;
            if (open.isEmpty()) inserted++;
            else open.pop();
        }
        return inserted + 2 * open.size();
    }
}
