package com.jk.explore.problems.leetcode.p1717.v2;

import java.util.*;

public class MaximumGain {

    public int maximumGain(String s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int high = Math.max(x, y), low = Math.min(x, y), open = 0, rest = 0, gain = 0;
        for (char c : s.toCharArray()) {
            if (c == first) open++;
            else if (c == second) {
                if (open > 0) {
                    open--;
                    gain += high;
                } else rest++;
            } else {
                gain += low * Math.min(open, rest);
                open = rest = 0;
            }
        }
        return gain + low * Math.min(open, rest);
    }
}
