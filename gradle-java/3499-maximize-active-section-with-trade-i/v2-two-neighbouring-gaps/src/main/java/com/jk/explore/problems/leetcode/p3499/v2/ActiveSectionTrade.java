package com.jk.explore.problems.leetcode.p3499.v2;

import java.util.*;

public class ActiveSectionTrade {

    public int maxActiveSectionsAfterTrade(String s) {
        int ones = 0, before = 0, gain = 0;
        for (int i = 0, j = 0; i < s.length(); i = j) {
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            if (s.charAt(i) == '1') {
                ones += j - i;
                continue;
            }
            if (before > 0) gain = Math.max(gain, before + j - i);
            before = j - i;
        }
        return ones + gain;
    }
}
