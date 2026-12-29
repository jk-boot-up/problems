package com.jk.explore.problems.leetcode.p0869.v1;

import java.util.*;

public class ReorderedPowerOfTwo {

    public boolean reorderedPowerOf2(int n) {
        char[] digits = String.valueOf(n).toCharArray();
        return build(digits, new boolean[digits.length], 0, 0);
    }

    private boolean build(char[] digits, boolean[] used, int placed, long number) {
        if (placed == digits.length) return (number & number - 1) == 0;
        for (int i = 0; i < digits.length; i++) {
            if (used[i] || placed == 0 && digits[i] == '0') continue;
            used[i] = true;
            if (build(digits, used, placed + 1, 10 * number + digits[i] - '0')) return true;
            used[i] = false;
        }
        return false;
    }
}
