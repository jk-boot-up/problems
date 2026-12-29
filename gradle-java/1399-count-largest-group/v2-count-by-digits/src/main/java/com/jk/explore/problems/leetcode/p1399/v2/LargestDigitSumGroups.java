package com.jk.explore.problems.leetcode.p1399.v2;

import java.util.*;

public class LargestDigitSumGroups {

    public int countLargestGroup(int n) {
        String digits = String.valueOf(n);
        int[] free = new int[9 * digits.length() + 1];
        int own = 0;
        for (char c : digits.toCharArray()) {
            int[] next = new int[free.length];
            for (int s = 0; s < free.length; s++)
                for (int d = 0; d < 10 && free[s] > 0; d++) next[s + d] += free[s];
            for (int d = 0; d < c - '0'; d++) next[own + d]++;
            own += c - '0';
            free = next;
        }
        free[own]++;
        free[0]--;
        int max = 0, groups = 0;
        for (int size : free) {
            if (size > max) {
                max = size;
                groups = 0;
            }
            if (size == max) groups++;
        }
        return groups;
    }
}
