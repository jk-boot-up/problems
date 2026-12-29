package com.jk.explore.problems.leetcode.p1413.v2;

import java.util.*;

public class MinimumStartValue {

    public int minStartValue(int[] nums) {
        int sum = 0, low = 0;
        for (int x : nums) {
            sum += x;
            low = Math.min(low, sum);
        }
        return 1 - low;
    }
}
