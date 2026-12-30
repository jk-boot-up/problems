package com.jk.explore.problems.leetcode.p1647.v2;

import java.util.Arrays;

public class UniqueFrequencies {

    public int minDeletions(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        Arrays.sort(count);
        int deletions = 0, limit = Integer.MAX_VALUE;
        for (int i = 25; i >= 0; i--) {
            int keep = Math.min(count[i], limit);
            deletions += count[i] - keep;
            limit = Math.max(0, keep - 1);
        }
        return deletions;
    }
}
