package com.jk.explore.problems.leetcode.p0859.v1;

import java.util.Arrays;

public class BuddyStrings {

    public boolean buddyStrings(String s, String goal) {
        char[] a = s.toCharArray(), g = goal.toCharArray();
        for (int i = 0; i < a.length; i++) {
            for (int j = i + 1; j < a.length; j++) {
                swap(a, i, j);
                if (Arrays.equals(a, g)) return true;
                swap(a, i, j);
            }
        }
        return false;
    }

    private void swap(char[] a, int i, int j) {
        char t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
