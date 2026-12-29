package com.jk.explore.problems.leetcode.p0520.v2;

import java.util.*;

public class DetectCapital {

    public boolean detectCapitalUse(String word) {
        int capitals = 0;
        for (char c : word.toCharArray()) if (Character.isUpperCase(c)) capitals++;
        return capitals == 0 || capitals == word.length() || capitals == 1 && Character.isUpperCase(word.charAt(0));
    }
}
