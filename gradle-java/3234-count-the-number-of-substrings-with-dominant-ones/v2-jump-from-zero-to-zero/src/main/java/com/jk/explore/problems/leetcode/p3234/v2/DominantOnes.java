package com.jk.explore.problems.leetcode.p3234.v2;

import java.util.*;

public class DominantOnes {

    public int numberOfSubstrings(String s) {
        int n = s.length(), total = 0;
        int[] before = new int[n + 1]; // places from 1 on: the last zero before this place, or 0
        for (int i = 1; i <= n; i++) before[i] = i == 1 || s.charAt(i - 2) == '0' ? i - 1 : before[i - 1];
        for (int end = 1; end <= n; end++) {
            int zeros = s.charAt(end - 1) == '0' ? 1 : 0;
            for (int start = end; start > 0 && zeros * zeros <= n; start = before[start], zeros++) {
                int ones = end - before[start] - zeros;
                if (ones >= zeros * zeros) total += Math.min(start - before[start], ones - zeros * zeros + 1);
            }
        }
        return total;
    }
}
