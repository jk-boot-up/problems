package com.jk.explore.problems.leetcode.p1190.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ReverseParentheses {

    public String reverseParentheses(String s) {
        StringBuilder out = new StringBuilder();
        Deque<Integer> starts = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(') starts.push(out.length());
            else if (c == ')') {
                int from = starts.pop();
                String part = new StringBuilder(out.substring(from)).reverse().toString();
                out.replace(from, out.length(), part);
            } else out.append(c);
        }
        return out.toString();
    }
}
