package com.jk.explore.problems.leetcode.p1163.v1;

import java.util.*;

public class LastSubstring {

    public String lastSubstring(String s) {
        int best = 0;
        for (int i = 1; i < s.length(); i++) {
            int k = 0;
            while (i + k < s.length() && s.charAt(i + k) == s.charAt(best + k)) k++;
            if (i + k < s.length() && s.charAt(i + k) > s.charAt(best + k)) best = i;
        }
        return s.substring(best);
    }
}
