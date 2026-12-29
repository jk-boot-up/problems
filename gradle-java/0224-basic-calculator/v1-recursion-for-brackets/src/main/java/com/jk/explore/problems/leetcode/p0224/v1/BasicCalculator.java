package com.jk.explore.problems.leetcode.p0224.v1;

import java.util.*;

public class BasicCalculator {

    private String s;
    private int pos;

    public int calculate(String s) {
        this.s = s;
        pos = 0;
        return sum();
    }

    private int sum() {
        int total = 0, sign = 1;
        while (pos < s.length()) {
            char c = s.charAt(pos++);
            if (c == ')') break;
            if (c == '+') sign = 1;
            if (c == '-') sign = -1;
            if (c == '(') total += sign * sum();
            if (Character.isDigit(c)) {
                int number = c - '0';
                while (pos < s.length() && Character.isDigit(s.charAt(pos))) number = 10 * number + s.charAt(pos++) - '0';
                total += sign * number;
            }
        }
        return total;
    }
}
