package com.jk.explore.problems.leetcode.p0075.v1;

import java.util.*;

public class SortColors {

    public void sortColors(int[] nums) {
        int[] count = new int[3];
        for (int x : nums) count[x]++;
        int i = 0;
        for (int color = 0; color < 3; color++) while (count[color]-- > 0) nums[i++] = color;
    }
}
