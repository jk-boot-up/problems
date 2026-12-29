package com.jk.explore.problems.leetcode.p1653.v2;

import java.util.*;

public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int n = s.length(), before = 0;
        int[] after = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) after[i] = after[i + 1] + (s.charAt(i) == 'a' ? 1 : 0);
        int best = after[0];
        for (int k = 1; k <= n; k++) {
            if (s.charAt(k - 1) == 'b') before++;
            best = Math.min(best, before + after[k]);
        }
        return best;
    }
}
