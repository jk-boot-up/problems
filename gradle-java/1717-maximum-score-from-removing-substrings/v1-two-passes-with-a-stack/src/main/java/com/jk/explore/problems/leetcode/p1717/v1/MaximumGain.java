package com.jk.explore.problems.leetcode.p1717.v1;

import java.util.*;

public class MaximumGain {

    private int gain;

    public int maximumGain(String s, int x, int y) {
        gain = 0;
        String high = x >= y ? "ab" : "ba", low = x >= y ? "ba" : "ab";
        remove(remove(s, high, Math.max(x, y)), low, Math.min(x, y));
        return gain;
    }

    private String remove(String s, String pair, int points) {
        StringBuilder stack = new StringBuilder();
        for (char c : s.toCharArray()) {
            int top = stack.length() - 1;
            if (top >= 0 && stack.charAt(top) == pair.charAt(0) && c == pair.charAt(1)) {
                stack.setLength(top);
                gain += points;
            } else stack.append(c);
        }
        return stack.toString();
    }
}
