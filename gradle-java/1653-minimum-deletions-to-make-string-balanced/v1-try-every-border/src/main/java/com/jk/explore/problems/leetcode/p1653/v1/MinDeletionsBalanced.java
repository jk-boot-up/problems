package com.jk.explore.problems.leetcode.p1653.v1;

import java.util.*;

public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int best = s.length();
        for (int k = 0; k <= s.length(); k++) {
            int wrong = 0;
            for (int i = 0; i < s.length(); i++) if (s.charAt(i) == (i < k ? 'b' : 'a')) wrong++;
            best = Math.min(best, wrong);
        }
        return best;
    }
}
