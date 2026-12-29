package com.jk.explore.problems.leetcode.p0316.v1;

import java.util.*;

public class RemoveDuplicateLetters {

    public String removeDuplicateLetters(String s) {
        StringBuilder out = new StringBuilder();
        while (!s.isEmpty()) {
            int[] left = new int[128];
            for (char c : s.toCharArray()) left[c]++;
            int best = 0;
            for (int i = 0; i < s.length(); i++) {
                if (s.charAt(i) < s.charAt(best)) best = i;
                if (--left[s.charAt(i)] == 0) break;
            }
            char c = s.charAt(best);
            out.append(c);
            s = s.substring(best + 1).replace(String.valueOf(c), "");
        }
        return out.toString();
    }
}
