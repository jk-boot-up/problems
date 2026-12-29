package com.jk.explore.problems.leetcode.p1347.v1;

import java.util.*;

public class MinStepsAnagram {

    public int minSteps(String s, String t) {
        StringBuilder left = new StringBuilder(t);
        for (char c : s.toCharArray()) {
            int i = left.indexOf(String.valueOf(c));
            if (i >= 0) left.deleteCharAt(i);
        }
        return left.length();
    }
}
