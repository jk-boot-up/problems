package com.jk.explore.problems.leetcode.p1432.v2;

import java.util.*;

public class MaxDifferenceDigits {

    public int maxDiff(int num) {
        String s = String.valueOf(num), high = s, low = s;
        for (char c : s.toCharArray()) {
            if (c == '9') continue;
            high = s.replace(c, '9');
            break;
        }
        if (s.charAt(0) != '1') low = s.replace(s.charAt(0), '1');
        else for (char c : s.toCharArray()) {
            if (c <= '1') continue;
            low = s.replace(c, '0');
            break;
        }
        return Integer.parseInt(high) - Integer.parseInt(low);
    }
}
