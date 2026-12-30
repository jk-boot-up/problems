package com.jk.explore.problems.leetcode.p3330.v2;

public class PossibleOriginals {

    public int possibleStringCount(String word) {
        int count = 1;
        for (int i = 1; i < word.length(); i++) if (word.charAt(i) == word.charAt(i - 1)) count++;
        return count;
    }
}
