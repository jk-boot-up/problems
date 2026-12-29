package com.jk.explore.problems.leetcode.p0540.v1;

import java.util.*;

public class SingleElementSorted {

    public int singleNonDuplicate(int[] nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
}
