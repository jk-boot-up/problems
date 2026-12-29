package com.jk.explore.problems.leetcode.p0991.v2;

import java.util.*;

public class BrokenCalculator {

    public int brokenCalc(int startValue, int target) {
        int operations = 0;
        while (target > startValue) {
            target = target % 2 == 0 ? target / 2 : target + 1;
            operations++;
        }
        return operations + startValue - target;
    }
}
