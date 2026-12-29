package com.jk.explore.problems.leetcode.p1910.v2;

import java.util.*;

public class RemoveOccurrences {

    public String removeOccurrences(String s, String part) {
        int m = part.length();
        int[] fail = new int[m], matched = new int[s.length() + 1];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && part.charAt(i) != part.charAt(k)) k = fail[k - 1];
            if (part.charAt(i) == part.charAt(k)) k++;
            fail[i] = k;
        }
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) {
            int k = matched[out.length()];
            while (k > 0 && c != part.charAt(k)) k = fail[k - 1];
            if (c == part.charAt(k)) k++;
            out.append(c);
            if (k == m) out.setLength(out.length() - m);
            else matched[out.length()] = k;
        }
        return out.toString();
    }
}
