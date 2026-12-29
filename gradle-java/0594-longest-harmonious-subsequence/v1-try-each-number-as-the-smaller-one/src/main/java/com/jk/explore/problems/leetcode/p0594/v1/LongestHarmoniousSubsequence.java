package com.jk.explore.problems.leetcode.p0594.v1;

import java.util.*;

public class LongestHarmoniousSubsequence {

    public int findLHS(int[] nums) {
        int best = 0;
        for (int x : nums) {
            int same = 0, larger = 0;
            for (int y : nums) {
                if (y == x) same++;
                else if (y - 1 == x) larger++;
            }
            if (larger > 0) best = Math.max(best, same + larger);
        }
        return best;
    }
}
