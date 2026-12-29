package com.jk.explore.problems.leetcode.p2874.v2;

import java.util.*;

public class OrderedTripletValue {

    public long maximumTripletValue(int[] nums) {
        long best = 0;
        int max = 0, difference = 0;
        for (int x : nums) {
            best = Math.max(best, (long) difference * x);
            difference = Math.max(difference, max - x);
            max = Math.max(max, x);
        }
        return best;
    }
}
