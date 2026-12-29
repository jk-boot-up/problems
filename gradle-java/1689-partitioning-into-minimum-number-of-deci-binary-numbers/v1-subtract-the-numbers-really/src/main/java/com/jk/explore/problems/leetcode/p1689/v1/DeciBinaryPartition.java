package com.jk.explore.problems.leetcode.p1689.v1;

import java.util.*;

public class DeciBinaryPartition {

    public int minPartitions(String n) {
        char[] digits = n.toCharArray();
        int count = 0;
        while (true) {
            boolean changed = false;
            for (int i = 0; i < digits.length; i++) {
                if (digits[i] == '0') continue;
                digits[i]--;
                changed = true;
            }
            if (!changed) return count;
            count++;
        }
    }
}
