package com.jk.explore.problems.leetcode.p0405.v2;

import java.util.*;

public class ToHex {

    public String toHex(int num) {
        if (num == 0) return "0";
        StringBuilder out = new StringBuilder();
        for (; num != 0; num >>>= 4) out.append("0123456789abcdef".charAt(num & 15));
        return out.reverse().toString();
    }
}
