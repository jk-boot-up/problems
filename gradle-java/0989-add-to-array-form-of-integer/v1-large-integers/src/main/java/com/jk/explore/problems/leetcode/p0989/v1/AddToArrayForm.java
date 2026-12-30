package com.jk.explore.problems.leetcode.p0989.v1;

import java.util.ArrayList;
import java.util.List;

public class AddToArrayForm {

    public List<Integer> addToArrayForm(int[] num, int k) {
        StringBuilder text = new StringBuilder();
        for (int d : num) text.append(d);
        String sum = new java.math.BigInteger(text.toString()).add(java.math.BigInteger.valueOf(k)).toString();
        List<Integer> out = new ArrayList<>();
        for (char c : sum.toCharArray()) out.add(c - '0');
        return out;
    }
}
