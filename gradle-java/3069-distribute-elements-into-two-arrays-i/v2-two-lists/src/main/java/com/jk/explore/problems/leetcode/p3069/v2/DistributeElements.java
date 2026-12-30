package com.jk.explore.problems.leetcode.p3069.v2;

import java.util.ArrayList;
import java.util.List;

public class DistributeElements {

    public int[] resultArray(int[] nums) {
        List<Integer> a = new ArrayList<>(List.of(nums[0])), b = new ArrayList<>(List.of(nums[1]));
        for (int i = 2; i < nums.length; i++) (a.getLast() > b.getLast() ? a : b).add(nums[i]);
        a.addAll(b);
        return a.stream().mapToInt(Integer::intValue).toArray();
    }
}
