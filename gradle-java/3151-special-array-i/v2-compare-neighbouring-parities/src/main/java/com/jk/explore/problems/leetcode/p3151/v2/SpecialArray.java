package com.jk.explore.problems.leetcode.p3151.v2;

import java.util.*;

public class SpecialArray {

    public boolean isArraySpecial(int[] nums) {
        for (int i = 1; i < nums.length; i++) if (nums[i] % 2 == nums[i - 1] % 2) return false;
        return true;
    }
}
