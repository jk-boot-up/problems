package com.jk.explore.problems.leetcode.p1608.v1;

import java.util.*;

public class SpecialArray {

    public int specialArray(int[] nums) {
        for (int x = 1; x <= nums.length; x++) {
            int atLeast = 0;
            for (int v : nums) if (v >= x) atLeast++;
            if (atLeast == x) return x;
        }
        return -1;
    }
}
