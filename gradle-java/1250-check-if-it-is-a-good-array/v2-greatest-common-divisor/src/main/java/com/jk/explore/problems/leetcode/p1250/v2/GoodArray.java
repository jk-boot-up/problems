package com.jk.explore.problems.leetcode.p1250.v2;

import java.util.*;

public class GoodArray {

    public boolean isGoodArray(int[] nums) {
        int gcd = 0;
        for (int x : nums) {
            while (x > 0) {
                int rest = gcd % x;
                gcd = x;
                x = rest;
            }
            if (gcd == 1) return true;
        }
        return false;
    }
}
