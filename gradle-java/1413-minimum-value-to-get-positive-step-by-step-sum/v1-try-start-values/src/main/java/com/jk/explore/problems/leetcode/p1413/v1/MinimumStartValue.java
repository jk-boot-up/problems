package com.jk.explore.problems.leetcode.p1413.v1;

import java.util.*;

public class MinimumStartValue {

    public int minStartValue(int[] nums) {
        for (int start = 1; ; start++) {
            int sum = start;
            boolean ok = true;
            for (int x : nums) {
                sum += x;
                ok &= sum >= 1;
            }
            if (ok) return start;
        }
    }
}
