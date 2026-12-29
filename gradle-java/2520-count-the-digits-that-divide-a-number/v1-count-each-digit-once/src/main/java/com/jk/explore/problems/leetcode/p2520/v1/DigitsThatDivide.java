package com.jk.explore.problems.leetcode.p2520.v1;

import java.util.*;

public class DigitsThatDivide {

    public int countDigits(int num) {
        int[] times = new int[10];
        for (char c : String.valueOf(num).toCharArray()) times[c - '0']++;
        int count = 0;
        for (int d = 1; d < 10; d++) if (times[d] > 0 && num % d == 0) count += times[d];
        return count;
    }
}
