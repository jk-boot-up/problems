package com.jk.explore.problems.leetcode.p3005.v2;

import java.util.*;

public class MaxFrequencyElements {

    public int maxFrequencyElements(int[] nums) {
        int[] count = new int[101];
        int most = 0, total = 0;
        for (int x : nums) {
            int c = ++count[x];
            if (c > most) {
                most = c;
                total = c;
            } else if (c == most) total += c;
        }
        return total;
    }
}
