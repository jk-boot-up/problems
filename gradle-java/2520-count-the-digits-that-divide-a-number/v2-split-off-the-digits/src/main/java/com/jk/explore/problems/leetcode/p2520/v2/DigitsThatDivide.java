package com.jk.explore.problems.leetcode.p2520.v2;

import java.util.*;

public class DigitsThatDivide {

    public int countDigits(int num) {
        int count = 0;
        for (int rest = num; rest > 0; rest /= 10) if (num % (rest % 10) == 0) count++;
        return count;
    }
}
