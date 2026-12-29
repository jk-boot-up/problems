package com.jk.explore.problems.leetcode.p1295.v1;

import java.util.*;

public class EvenNumberOfDigits {

    public int findNumbers(int[] nums) {
        int count = 0;
        for (int x : nums) if (String.valueOf(x).length() % 2 == 0) count++;
        return count;
    }
}
