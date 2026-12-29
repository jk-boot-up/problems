package com.jk.explore.problems.leetcode.p0821.v1;

import java.util.*;

public class DistanceToCharacter {

    public int[] shortestToChar(String s, char c) {
        int n = s.length();
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            int d = 0;
            while (!(i - d >= 0 && s.charAt(i - d) == c || i + d < n && s.charAt(i + d) == c)) d++;
            out[i] = d;
        }
        return out;
    }
}
