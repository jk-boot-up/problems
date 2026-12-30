package com.jk.explore.problems.leetcode.p0389.v1;

import java.util.Arrays;

public class FindTheDifference {

    public char findTheDifference(String s, String t) {
        char[] a = s.toCharArray(), b = t.toCharArray();
        Arrays.sort(a);
        Arrays.sort(b);
        for (int i = 0; i < a.length; i++) if (a[i] != b[i]) return b[i];
        return b[b.length - 1];
    }
}
