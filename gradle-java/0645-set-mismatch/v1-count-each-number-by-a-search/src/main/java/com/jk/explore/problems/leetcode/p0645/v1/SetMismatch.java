package com.jk.explore.problems.leetcode.p0645.v1;

import java.util.*;

public class SetMismatch {

    public int[] findErrorNums(int[] nums) {
        int[] out = new int[2];
        for (int x = 1; x <= nums.length; x++) {
            int count = 0;
            for (int y : nums) if (y == x) count++;
            if (count == 2) out[0] = x;
            if (count == 0) out[1] = x;
        }
        return out;
    }
}
