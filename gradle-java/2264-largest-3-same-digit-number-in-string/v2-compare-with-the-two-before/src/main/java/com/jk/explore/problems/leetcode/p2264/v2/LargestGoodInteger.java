package com.jk.explore.problems.leetcode.p2264.v2;

import java.util.*;

public class LargestGoodInteger {

    public String largestGoodInteger(String num) {
        int best = -1;
        for (int i = 2; i < num.length(); i++) {
            char c = num.charAt(i);
            if (c == num.charAt(i - 1) && c == num.charAt(i - 2)) best = Math.max(best, c - '0');
        }
        return best < 0 ? "" : String.valueOf(best).repeat(3);
    }
}
