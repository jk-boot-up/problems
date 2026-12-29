package com.jk.explore.problems.leetcode.p3208.v1;

import java.util.*;

public class AlternatingGroups {

    public int numberOfAlternatingGroups(int[] colors, int k) {
        int n = colors.length, groups = 0;
        for (int i = 0; i < n; i++) {
            int length = 1;
            while (length < k && colors[(i + length) % n] != colors[(i + length - 1) % n]) length++;
            if (length == k) groups++;
        }
        return groups;
    }
}
