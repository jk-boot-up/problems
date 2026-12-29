package com.jk.explore.problems.leetcode.p1967.v1;

import java.util.*;

public class CountPatternsInWord {

    public int numOfStrings(String[] patterns, String word) {
        int count = 0;
        for (String p : patterns) if (word.contains(p)) count++;
        return count;
    }
}
