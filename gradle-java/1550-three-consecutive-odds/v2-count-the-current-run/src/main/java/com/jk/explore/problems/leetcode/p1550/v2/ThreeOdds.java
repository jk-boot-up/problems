package com.jk.explore.problems.leetcode.p1550.v2;

import java.util.*;

public class ThreeOdds {

    public boolean threeConsecutiveOdds(int[] arr) {
        int run = 0;
        for (int x : arr) {
            run = x % 2 == 1 ? run + 1 : 0;
            if (run == 3) return true;
        }
        return false;
    }
}
