package com.jk.explore.problems.leetcode.p0324.v2;

import java.util.*;

public class WiggleSortTwo {

    public void wiggleSort(int[] nums) {
        int[] count = new int[5001];
        for (int x : nums) count[x]++;
        int value = 5000;
        for (int start = 1; start >= 0; start--) {
            for (int i = start; i < nums.length; i += 2) {
                while (count[value] == 0) value--;
                nums[i] = value;
                count[value]--;
            }
        }
    }
}
