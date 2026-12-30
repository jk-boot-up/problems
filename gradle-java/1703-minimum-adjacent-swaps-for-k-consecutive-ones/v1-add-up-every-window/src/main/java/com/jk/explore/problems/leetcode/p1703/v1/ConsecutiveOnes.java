package com.jk.explore.problems.leetcode.p1703.v1;

import java.util.ArrayList;
import java.util.List;

public class ConsecutiveOnes {

    public int minMoves(int[] nums, int k) {
        List<Integer> at = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) if (nums[i] == 1) at.add(i);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i + k <= at.size(); i++) {
            int mid = i + k / 2, cost = 0;
            for (int j = i; j < i + k; j++) cost += Math.abs(at.get(j) - at.get(mid)) - Math.abs(j - mid);
            best = Math.min(best, cost);
        }
        return best;
    }
}
