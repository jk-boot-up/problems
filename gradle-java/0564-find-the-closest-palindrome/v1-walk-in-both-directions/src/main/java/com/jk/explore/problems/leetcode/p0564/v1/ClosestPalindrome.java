package com.jk.explore.problems.leetcode.p0564.v1;

import java.util.*;

public class ClosestPalindrome {

    public String nearestPalindromic(String n) {
        long number = Long.parseLong(n);
        for (long distance = 1; ; distance++) {
            if (number >= distance && isPalindrome(number - distance)) return String.valueOf(number - distance);
            if (isPalindrome(number + distance)) return String.valueOf(number + distance);
        }
    }

    private boolean isPalindrome(long x) {
        long reversed = 0;
        for (long rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
        return reversed == x;
    }
}
