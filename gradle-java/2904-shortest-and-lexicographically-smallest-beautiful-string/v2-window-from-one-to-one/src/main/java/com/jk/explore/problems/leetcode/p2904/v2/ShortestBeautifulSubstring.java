package com.jk.explore.problems.leetcode.p2904.v2;

import java.util.*;

public class ShortestBeautifulSubstring {

    public String shortestBeautifulSubstring(String s, int k) {
        String best = "";
        for (int l = 0, r = 0, ones = 0; r < s.length(); r++) {
            ones += s.charAt(r) - '0';
            while (ones > k || l < r && s.charAt(l) == '0') ones -= s.charAt(l++) - '0';
            if (ones < k) continue;
            String t = s.substring(l, r + 1);
            if (best.isEmpty() || t.length() < best.length() || t.length() == best.length() && t.compareTo(best) < 0) best = t;
        }
        return best;
    }
}
