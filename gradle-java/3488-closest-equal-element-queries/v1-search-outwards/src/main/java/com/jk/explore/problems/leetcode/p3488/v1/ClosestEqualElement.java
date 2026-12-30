package com.jk.explore.problems.leetcode.p3488.v1;

import java.util.ArrayList;
import java.util.List;

public class ClosestEqualElement {

    public List<Integer> solveQueries(int[] nums, int[] queries) {
        int n = nums.length;
        List<Integer> out = new ArrayList<>();
        for (int q : queries) {
            int d = 1;
            while (2 * d <= n && nums[(q + d) % n] != nums[q] && nums[(q - d + n) % n] != nums[q]) d++;
            out.add(2 * d <= n ? d : -1);
        }
        return out;
    }
}
