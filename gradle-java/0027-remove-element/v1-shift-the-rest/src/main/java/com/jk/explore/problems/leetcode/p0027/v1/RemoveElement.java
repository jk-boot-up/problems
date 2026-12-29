package com.jk.explore.problems.leetcode.p0027.v1;

import java.util.*;

public class RemoveElement {

    public int removeElement(int[] nums, int val) {
        int size = nums.length, i = 0;
        while (i < size) {
            if (nums[i] != val) {
                i++;
                continue;
            }
            for (int j = i + 1; j < size; j++) nums[j - 1] = nums[j];
            size--;
        }
        return size;
    }
}
