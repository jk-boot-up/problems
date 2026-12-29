package com.jk.explore.problems.leetcode.p1347.v2;

import java.util.*;

public class MinStepsAnagram {

    public int minSteps(String s, String t) {
        int[] diff = new int[26];
        for (int i = 0; i < s.length(); i++) {
            diff[s.charAt(i) - 'a']++;
            diff[t.charAt(i) - 'a']--;
        }
        int steps = 0;
        for (int d : diff) steps += Math.max(0, d);
        return steps;
    }
}
