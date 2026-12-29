package com.jk.explore.problems.leetcode.p1614.v2;

import java.util.*;

public class MaxNestingDepth {

    public int maxDepth(String s) {
        int depth = 0, best = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') best = Math.max(best, ++depth);
            else if (c == ')') depth--;
        }
        return best;
    }
}
