package com.jk.explore.problems.leetcode.p0316.v2;

import java.util.*;

public class RemoveDuplicateLetters {

    public String removeDuplicateLetters(String s) {
        int[] last = new int[128];
        for (int i = 0; i < s.length(); i++) last[s.charAt(i)] = i;
        boolean[] used = new boolean[128];
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (used[c]) continue;
            while (!out.isEmpty() && out.charAt(out.length() - 1) > c && last[out.charAt(out.length() - 1)] > i) {
                used[out.charAt(out.length() - 1)] = false;
                out.setLength(out.length() - 1);
            }
            out.append(c);
            used[c] = true;
        }
        return out.toString();
    }
}
