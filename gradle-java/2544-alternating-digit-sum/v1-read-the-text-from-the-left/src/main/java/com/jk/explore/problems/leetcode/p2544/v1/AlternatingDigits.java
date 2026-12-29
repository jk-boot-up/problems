package com.jk.explore.problems.leetcode.p2544.v1;

import java.util.*;

public class AlternatingDigits {

    public int alternateDigitSum(int n) {
        int sum = 0, sign = 1;
        for (char c : String.valueOf(n).toCharArray()) {
            sum += sign * (c - '0');
            sign = -sign;
        }
        return sum;
    }
}
