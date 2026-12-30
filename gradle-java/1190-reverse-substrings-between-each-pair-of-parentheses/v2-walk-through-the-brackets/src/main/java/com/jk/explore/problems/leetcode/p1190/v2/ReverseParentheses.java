package com.jk.explore.problems.leetcode.p1190.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class ReverseParentheses {

    public String reverseParentheses(String s) {
        int n = s.length();
        int[] partner = new int[n];
        Deque<Integer> open = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '(') open.push(i);
            if (s.charAt(i) == ')') {
                partner[i] = open.pop();
                partner[partner[i]] = i;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int i = 0, step = 1; i < n; i += step) {
            if (Character.isLetter(s.charAt(i))) out.append(s.charAt(i));
            else {
                i = partner[i];
                step = -step;
            }
        }
        return out.toString();
    }
}
