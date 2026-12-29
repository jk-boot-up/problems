package com.jk.explore.problems.leetcode.p0405.v1;

import java.util.*;

public class ToHex {

    public String toHex(int num) {
        long value = num < 0 ? num + (1L << 32) : num;
        String out = "";
        do {
            int digit = (int) (value % 16);
            out = (char) (digit < 10 ? '0' + digit : 'a' + digit - 10) + out;
            value /= 16;
        } while (value > 0);
        return out;
    }
}
