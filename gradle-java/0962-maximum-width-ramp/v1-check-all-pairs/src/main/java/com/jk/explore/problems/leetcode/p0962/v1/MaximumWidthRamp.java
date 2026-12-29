package com.jk.explore.problems.leetcode.p0962.v1;

import java.util.*;

public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = nums.length - 1; j - i > best; j--)
                if (nums[i] <= nums[j]) best = j - i;
        return best;
    }
}
