package com.jk.explore.problems.leetcode.p3151.v1;

import java.util.*;

public class SpecialArray {

    public boolean isArraySpecial(int[] nums) {
        for (int i = 0; i < nums.length; i++) if ((nums[i] + i) % 2 != nums[0] % 2) return false;
        return true;
    }
}
