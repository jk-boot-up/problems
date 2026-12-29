package com.jk.explore.problems.leetcode.p0072.v1;

import java.util.*;

public class EditDistance {

    public int minDistance(String word1, String word2) {
        return distance(word1, word1.length(), word2, word2.length());
    }

    private int distance(String a, int i, String b, int j) {
        if (i == 0 || j == 0) return i + j;
        if (a.charAt(i - 1) == b.charAt(j - 1)) return distance(a, i - 1, b, j - 1);
        int delete = distance(a, i - 1, b, j), insert = distance(a, i, b, j - 1), replace = distance(a, i - 1, b, j - 1);
        return 1 + Math.min(replace, Math.min(delete, insert));
    }
}
