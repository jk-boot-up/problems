package com.jk.explore.problems.leetcode.p1432.v1;

import java.util.*;

public class MaxDifferenceDigits {

    public int maxDiff(int num) {
        String s = String.valueOf(num);
        int high = num, low = num;
        for (char x = '0'; x <= '9'; x++) {
            for (char y = '0'; y <= '9'; y++) {
                String t = s.replace(x, y);
                if (t.charAt(0) == '0') continue;
                high = Math.max(high, Integer.parseInt(t));
                low = Math.min(low, Integer.parseInt(t));
            }
        }
        return high - low;
    }
}
