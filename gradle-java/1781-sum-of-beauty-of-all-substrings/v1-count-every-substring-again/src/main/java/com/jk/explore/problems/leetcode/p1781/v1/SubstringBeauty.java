package com.jk.explore.problems.leetcode.p1781.v1;

import java.util.*;

public class SubstringBeauty {

    public int beautySum(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++)
            for (int j = i; j < s.length(); j++) total += beauty(s, i, j);
        return total;
    }

    private int beauty(String s, int from, int to) {
        int[] count = new int[26];
        for (int i = from; i <= to; i++) count[s.charAt(i) - 'a']++;
        int most = 0, least = s.length();
        for (int c : count) {
            most = Math.max(most, c);
            if (c > 0) least = Math.min(least, c);
        }
        return most - least;
    }
}
