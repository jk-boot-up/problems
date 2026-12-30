package com.jk.explore.problems.leetcode.p0014.v1;

import java.util.Arrays;

public class LongestCommonPrefix {

    public String longestCommonPrefix(String[] strs) {
        String[] sorted = strs.clone();
        Arrays.sort(sorted);
        String first = sorted[0], last = sorted[sorted.length - 1];
        int length = 0;
        while (length < first.length() && length < last.length() && first.charAt(length) == last.charAt(length)) length++;
        return first.substring(0, length);
    }
}
