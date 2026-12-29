package com.jk.explore.problems.leetcode.p0334.v1;

import java.util.*;

public class IncreasingTriplet {

    public boolean increasingTriplet(int[] nums) {
        int n = nums.length;
        int[] least = nums.clone(), greatest = nums.clone();
        for (int i = 1; i < n; i++) least[i] = Math.min(least[i - 1], nums[i]);
        for (int i = n - 2; i >= 0; i--) greatest[i] = Math.max(greatest[i + 1], nums[i]);
        for (int i = 0; i < n; i++) if (least[i] < nums[i] && nums[i] < greatest[i]) return true;
        return false;
    }
}
