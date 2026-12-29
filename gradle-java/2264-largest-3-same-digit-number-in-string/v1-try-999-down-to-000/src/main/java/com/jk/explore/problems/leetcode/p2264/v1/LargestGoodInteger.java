package com.jk.explore.problems.leetcode.p2264.v1;

import java.util.*;

public class LargestGoodInteger {

    public String largestGoodInteger(String num) {
        for (int d = 9; d >= 0; d--) {
            String good = String.valueOf(d).repeat(3);
            if (num.contains(good)) return good;
        }
        return "";
    }
}
