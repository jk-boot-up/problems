package com.jk.explore.problems.leetcode.p0132.v1;

import java.util.*;

public class PalindromePartitioningII {

    public int minCut(String s) {
        return cuts(s, 0);
    }

    private int cuts(String s, int from) {
        if (palindrome(s, from, s.length() - 1)) return 0;
        int best = Integer.MAX_VALUE;
        for (int end = from; end < s.length() - 1; end++)
            if (palindrome(s, from, end)) best = Math.min(best, 1 + cuts(s, end + 1));
        return best;
    }

    private boolean palindrome(String s, int i, int j) {
        while (i < j) if (s.charAt(i++) != s.charAt(j--)) return false;
        return true;
    }
}
