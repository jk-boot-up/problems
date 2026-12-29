package com.jk.explore.problems.leetcode.p0201.v1;

import java.util.*;

public class RangeBitwiseAnd {

    public int rangeBitwiseAnd(int left, int right) {
        int out = left;
        for (long x = left; x <= right && out != 0; x++) out &= (int) x;
        return out;
    }
}
