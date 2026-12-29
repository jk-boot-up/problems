package com.jk.explore.problems.leetcode.p3234.v1;

import java.util.*;

public class DominantOnes {

    public int numberOfSubstrings(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            long zeros = 0, ones = 0;
            for (int j = i; j < s.length(); j++) {
                if (s.charAt(j) == '0') zeros++;
                else ones++;
                if (ones >= zeros * zeros) total++;
            }
        }
        return total;
    }
}
