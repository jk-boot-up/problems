package com.jk.explore.problems.leetcode.p0007.v1;

import java.util.*;

public class ReverseInteger {

    public int reverse(int x) {
        String digits = String.valueOf(Math.abs((long) x));
        long value = Long.parseLong(new StringBuilder(digits).reverse().toString());
        if (x < 0) value = -value;
        return value < Integer.MIN_VALUE || value > Integer.MAX_VALUE ? 0 : (int) value;
    }
}
