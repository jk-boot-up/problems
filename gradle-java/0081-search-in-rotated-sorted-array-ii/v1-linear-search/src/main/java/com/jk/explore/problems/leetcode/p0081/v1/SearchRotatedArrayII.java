package com.jk.explore.problems.leetcode.p0081.v1;

import java.util.*;

public class SearchRotatedArrayII {

    public boolean search(int[] nums, int target) {
        for (int x : nums) if (x == target) return true;
        return false;
    }
}
