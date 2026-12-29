package com.jk.explore.problems.leetcode.p2904.v1;

import java.util.*;

public class ShortestBeautifulSubstring {

    public String shortestBeautifulSubstring(String s, int k) {
        for (int length = k; length <= s.length(); length++) {
            String best = "";
            for (int i = 0; i + length <= s.length(); i++) {
                String t = s.substring(i, i + length);
                if (t.chars().filter(c -> c == '1').count() == k && (best.isEmpty() || t.compareTo(best) < 0)) best = t;
            }
            if (!best.isEmpty()) return best;
        }
        return "";
    }
}
