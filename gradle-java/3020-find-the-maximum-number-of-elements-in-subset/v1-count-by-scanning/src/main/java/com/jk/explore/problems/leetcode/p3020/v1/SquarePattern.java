package com.jk.explore.problems.leetcode.p3020.v1;

import java.util.*;

public class SquarePattern {

    public int maximumLength(int[] nums) {
        int best = 0;
        for (int start : nums) {
            if (start == 1) {
                int ones = count(nums, 1);
                best = Math.max(best, ones % 2 == 1 ? ones : ones - 1);
                continue;
            }
            int length = 0, copies;
            long x = start;
            for (; (copies = count(nums, x)) >= 2; x *= x) length += 2;
            best = Math.max(best, copies == 1 ? length + 1 : length - 1);
        }
        return best;
    }

    private int count(int[] nums, long x) {
        int copies = 0;
        for (int y : nums) if (x == y) copies++;
        return copies;
    }
}
