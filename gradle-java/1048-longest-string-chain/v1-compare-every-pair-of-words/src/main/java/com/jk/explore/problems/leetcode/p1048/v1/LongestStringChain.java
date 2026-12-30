package com.jk.explore.problems.leetcode.p1048.v1;

import java.util.Arrays;
import java.util.Comparator;

public class LongestStringChain {

    public int longestStrChain(String[] words) {
        String[] w = words.clone();
        Arrays.sort(w, Comparator.comparingInt(String::length));
        int[] dp = new int[w.length];
        int best = 0;
        for (int i = 0; i < w.length; i++) {
            for (int j = 0; j < i; j++) if (dp[j] > dp[i] && precedes(w[j], w[i])) dp[i] = dp[j];
            best = Math.max(best, ++dp[i]);
        }
        return best;
    }

    private boolean precedes(String a, String b) {
        if (a.length() + 1 != b.length()) return false;
        int i = 0;
        for (int j = 0; j < b.length() && i < a.length(); j++) if (a.charAt(i) == b.charAt(j)) i++;
        return i == a.length();
    }
}
