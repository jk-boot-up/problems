package com.jk.explore.problems.leetcode.p1653.v3;

import java.util.*;

public class MinDeletionsBalanced {

    public int minimumDeletions(String s) {
        int deletions = 0, b = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'b') b++;
            else deletions = Math.min(deletions + 1, b);
        }
        return deletions;
    }
}
