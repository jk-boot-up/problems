package com.jk.explore.problems.leetcode.p1668.v2;

import java.util.*;

public class MaximumRepeating {

    public int maxRepeating(String sequence, String word) {
        int m = word.length(), best = 0;
        int[] border = new int[m], run = new int[sequence.length() + 1];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && word.charAt(i) != word.charAt(k)) k = border[k - 1];
            if (word.charAt(i) == word.charAt(k)) k++;
            border[i] = k;
        }
        for (int end = 1, k = 0; end <= sequence.length(); end++) {
            char c = sequence.charAt(end - 1);
            while (k > 0 && (k == m || c != word.charAt(k))) k = border[k - 1];
            if (c == word.charAt(k)) k++;
            if (k == m) run[end] = run[end - m] + 1;
            best = Math.max(best, run[end]);
        }
        return best;
    }
}
