package com.jk.explore.problems.leetcode.p3208.v2;

import java.util.*;

public class AlternatingGroups {

    public int numberOfAlternatingGroups(int[] colors, int k) {
        int n = colors.length, run = 1, groups = 0;
        for (int i = 1; i < n + k - 1; i++) {
            run = colors[i % n] != colors[(i - 1) % n] ? run + 1 : 1;
            if (run >= k) groups++;
        }
        return groups;
    }
}
