package com.jk.explore.problems.leetcode.p0076.v1;

import java.util.*;

public class MinimumWindowSubstring {

    public String minWindow(String s, String t) {
        String best = "";
        for (int start = 0; start < s.length(); start++) {
            int[] need = new int[128];
            for (char c : t.toCharArray()) need[c]++;
            int missing = t.length();
            for (int end = start; end < s.length(); end++) {
                if (need[s.charAt(end)]-- > 0) missing--;
                if (missing > 0) continue;
                if (best.isEmpty() || end - start + 1 < best.length()) best = s.substring(start, end + 1);
                break;
            }
        }
        return best;
    }
}
