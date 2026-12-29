package com.jk.explore.problems.leetcode.p1614.v1;

import java.util.*;

public class MaxNestingDepth {

    public int maxDepth(String s) {
        s = s.replaceAll("[^()]", "");
        int rounds = 0;
        while (!s.isEmpty()) {
            StringBuilder next = new StringBuilder();
            for (int i = 0; i < s.length(); i++) {
                if (s.startsWith("()", i)) i++;
                else next.append(s.charAt(i));
            }
            s = next.toString();
            rounds++;
        }
        return rounds;
    }
}
