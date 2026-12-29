package com.jk.explore.problems.leetcode.p0796.v1;

import java.util.*;

public class RotateString {

    public boolean rotateString(String s, String goal) {
        int n = s.length();
        if (n != goal.length()) return false;
        for (int shift = 0; shift < n; shift++) {
            int i = 0;
            while (i < n && s.charAt((shift + i) % n) == goal.charAt(i)) i++;
            if (i == n) return true;
        }
        return false;
    }
}
