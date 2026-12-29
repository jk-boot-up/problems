package com.jk.explore.problems.leetcode.p0821.v2;

import java.util.*;

public class DistanceToCharacter {

    public int[] shortestToChar(String s, char c) {
        int n = s.length(), last = -n;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == c) last = i;
            out[i] = i - last;
        }
        last = 2 * n;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == c) last = i;
            out[i] = Math.min(out[i], last - i);
        }
        return out;
    }
}
