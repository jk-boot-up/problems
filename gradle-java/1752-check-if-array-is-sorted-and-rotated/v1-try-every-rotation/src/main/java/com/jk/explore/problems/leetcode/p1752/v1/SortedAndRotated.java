package com.jk.explore.problems.leetcode.p1752.v1;

import java.util.*;

public class SortedAndRotated {

    public boolean check(int[] nums) {
        int n = nums.length;
        for (int start = 0; start < n; start++) {
            int i = 1;
            while (i < n && nums[(start + i - 1) % n] <= nums[(start + i) % n]) i++;
            if (i == n) return true;
        }
        return false;
    }
}
