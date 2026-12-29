package com.jk.explore.problems.leetcode.p0201.v3;

import java.util.*;

public class RangeBitwiseAnd {

    public int rangeBitwiseAnd(int left, int right) {
        while (right > left) right &= right - 1;
        return right;
    }
}
