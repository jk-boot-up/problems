package com.jk.explore.problems.leetcode.p0420.v2;

import java.util.*;

public class StrongPassword {

    public int strongPasswordChecker(String password) {
        int n = password.length(), lower = 1, upper = 1, digit = 1, replacements = 0;
        int[] runs = new int[3]; // number of long runs by length % 3
        for (int i = 0, j; i < n; i = j) {
            char c = password.charAt(i);
            if (Character.isLowerCase(c)) lower = 0;
            else if (Character.isUpperCase(c)) upper = 0;
            else if (Character.isDigit(c)) digit = 0;
            for (j = i; j < n && password.charAt(j) == c; ) j++;
            if (j - i < 3) continue;
            replacements += (j - i) / 3;
            runs[(j - i) % 3]++;
        }
        int missing = lower + upper + digit;
        if (n < 6) return Math.max(6 - n, missing);
        if (n <= 20) return Math.max(replacements, missing);
        int delete = n - 20, left = delete;
        for (int cost = 1; cost <= 2; cost++) {
            int saved = Math.min(runs[cost - 1], left / cost);
            replacements -= saved;
            left -= saved * cost;
        }
        replacements = Math.max(0, replacements - left / 3);
        return delete + Math.max(replacements, missing);
    }
}
