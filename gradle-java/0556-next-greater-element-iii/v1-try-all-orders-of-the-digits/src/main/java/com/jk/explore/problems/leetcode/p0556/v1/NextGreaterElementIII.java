package com.jk.explore.problems.leetcode.p0556.v1;

import java.util.*;

public class NextGreaterElementIII {

    private long best;

    public int nextGreaterElement(int n) {
        best = Long.MAX_VALUE;
        build(String.valueOf(n), 0, n);
        return best > Integer.MAX_VALUE ? -1 : (int) best;
    }

    private void build(String rest, long number, int n) {
        if (rest.isEmpty()) {
            if (number > n) best = Math.min(best, number);
            return;
        }
        for (int i = 0; i < rest.length(); i++)
            if (rest.indexOf(rest.charAt(i)) == i)
                build(rest.substring(0, i) + rest.substring(i + 1), 10 * number + rest.charAt(i) - '0', n);
    }
}
