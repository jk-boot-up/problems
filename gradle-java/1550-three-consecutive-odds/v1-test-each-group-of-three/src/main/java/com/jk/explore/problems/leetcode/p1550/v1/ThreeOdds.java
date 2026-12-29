package com.jk.explore.problems.leetcode.p1550.v1;

import java.util.*;

public class ThreeOdds {

    public boolean threeConsecutiveOdds(int[] arr) {
        for (int i = 2; i < arr.length; i++) if ((arr[i - 2] & arr[i - 1] & arr[i] & 1) == 1) return true;
        return false;
    }
}
