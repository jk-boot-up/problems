package com.jk.explore.problems.leetcode.p3432.v1;

import java.util.*;

public class EvenPartitions {

    public int countPartitions(int[] nums) {
        int count = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            int difference = 0;
            for (int j = 0; j < nums.length; j++) difference += j <= i ? nums[j] : -nums[j];
            if (difference % 2 == 0) count++;
        }
        return count;
    }
}
