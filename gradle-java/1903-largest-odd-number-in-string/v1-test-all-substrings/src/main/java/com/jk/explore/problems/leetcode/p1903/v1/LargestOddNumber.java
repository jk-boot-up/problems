package com.jk.explore.problems.leetcode.p1903.v1;

import java.util.*;

public class LargestOddNumber {

    public String largestOddNumber(String num) {
        String best = "";
        for (int i = 0; i < num.length(); i++) {
            if (num.charAt(i) == '0') continue;
            for (int j = i; j < num.length(); j++) {
                if ((num.charAt(j) - '0') % 2 == 0) continue;
                String part = num.substring(i, j + 1);
                if (part.length() > best.length() || part.length() == best.length() && part.compareTo(best) > 0) best = part;
            }
        }
        return best;
    }
}
