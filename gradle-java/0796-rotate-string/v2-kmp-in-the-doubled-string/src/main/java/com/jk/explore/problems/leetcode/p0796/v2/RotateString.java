package com.jk.explore.problems.leetcode.p0796.v2;

import java.util.*;

public class RotateString {

    public boolean rotateString(String s, String goal) {
        int n = s.length();
        if (n != goal.length()) return false;
        int[] fail = new int[n];
        for (int i = 1, k = 0; i < n; i++) {
            while (k > 0 && goal.charAt(i) != goal.charAt(k)) k = fail[k - 1];
            if (goal.charAt(i) == goal.charAt(k)) k++;
            fail[i] = k;
        }
        for (int i = 0, k = 0; i < 2 * n; i++) {
            char c = s.charAt(i % n);
            while (k > 0 && c != goal.charAt(k)) k = fail[k - 1];
            if (c == goal.charAt(k)) k++;
            if (k == n) return true;
        }
        return false;
    }
}
