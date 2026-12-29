package com.jk.explore.problems.leetcode.p0664.v1;

import java.util.*;

public class StrangePrinter {

    public int strangePrinter(String s) {
        if (s.isEmpty()) return 0;
        int best = 1 + strangePrinter(s.substring(1));
        for (int k = 1; k < s.length(); k++)
            if (s.charAt(k) == s.charAt(0)) best = Math.min(best, strangePrinter(s.substring(0, k)) + strangePrinter(s.substring(k + 1)));
        return best;
    }
}
