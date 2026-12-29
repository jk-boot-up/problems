package com.jk.explore.problems.leetcode.p0066.v1;

import java.util.*;

public class PlusOne {

    public int[] plusOne(int[] digits) {
        StringBuilder text = new StringBuilder();
        for (int d : digits) text.append(d);
        java.math.BigInteger next = new java.math.BigInteger(text.toString()).add(java.math.BigInteger.ONE);
        return next.toString().chars().map(c -> c - '0').toArray();
    }
}
