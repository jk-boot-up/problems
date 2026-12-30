package com.jk.explore.problems.leetcode.p0448.v1;

import java.util.ArrayList;
import java.util.List;

public class FindDisappearedNumbers {

    public List<Integer> findDisappearedNumbers(int[] nums) {
        boolean[] seen = new boolean[nums.length + 1];
        for (int x : nums) seen[x] = true;
        List<Integer> out = new ArrayList<>();
        for (int x = 1; x <= nums.length; x++) if (!seen[x]) out.add(x);
        return out;
    }
}
