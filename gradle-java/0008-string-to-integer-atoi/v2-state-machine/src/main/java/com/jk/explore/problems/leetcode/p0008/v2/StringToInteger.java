package com.jk.explore.problems.leetcode.p0008.v2;

import java.util.*;

public class StringToInteger {

    private static final int START = 0, SIGN = 1, NUMBER = 2, END = 3;
    private static final int[][] NEXT = {
            {START, SIGN, NUMBER, END},
            {END, END, NUMBER, END},
            {END, END, NUMBER, END}};

    public int myAtoi(String s) {
        int state = START, sign = 1;
        long value = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int kind = c == ' ' ? 0 : c == '+' || c == '-' ? 1 : c >= '0' && c <= '9' ? 2 : 3;
            state = NEXT[state][kind];
            if (state == END) break;
            if (state == SIGN && c == '-') sign = -1;
            if (state == NUMBER) value = Math.min(10 * value + c - '0', sign > 0 ? Integer.MAX_VALUE : 1L + Integer.MAX_VALUE);
        }
        return (int) (sign * value);
    }
}
