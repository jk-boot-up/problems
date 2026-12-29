package com.jk.explore.problems.leetcode.p1781.v2;

import java.util.*;

public class SubstringBeauty {

    public int beautySum(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            for (int j = i; j < s.length(); j++) {
                count[s.charAt(j) - 'a']++;
                int most = 0, least = s.length();
                for (int c : count) {
                    most = Math.max(most, c);
                    if (c > 0) least = Math.min(least, c);
                }
                total += most - least;
            }
        }
        return total;
    }
}
