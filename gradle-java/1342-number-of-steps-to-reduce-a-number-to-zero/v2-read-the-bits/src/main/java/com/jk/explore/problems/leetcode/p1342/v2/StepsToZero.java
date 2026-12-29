package com.jk.explore.problems.leetcode.p1342.v2;

import java.util.*;

public class StepsToZero {

    public int numberOfSteps(int num) {
        if (num == 0) return 0;
        return Integer.bitCount(num) + 31 - Integer.numberOfLeadingZeros(num);
    }
}
