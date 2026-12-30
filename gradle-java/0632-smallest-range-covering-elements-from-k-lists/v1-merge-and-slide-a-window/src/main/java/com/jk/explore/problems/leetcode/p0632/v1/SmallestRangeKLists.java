package com.jk.explore.problems.leetcode.p0632.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class SmallestRangeKLists {

    public int[] smallestRange(List<List<Integer>> nums) {
        List<int[]> all = new ArrayList<>();
        for (int i = 0; i < nums.size(); i++) for (int x : nums.get(i)) all.add(new int[]{x, i});
        all.sort(Comparator.comparingInt(a -> a[0]));
        int[] count = new int[nums.size()], best = null;
        int left = 0, missing = nums.size();
        for (int[] e : all) {
            if (count[e[1]]++ == 0) missing--;
            while (missing == 0) {
                int[] f = all.get(left++);
                if (best == null || e[0] - f[0] < best[1] - best[0]) best = new int[]{f[0], e[0]};
                if (--count[f[1]] == 0) missing++;
            }
        }
        return best;
    }
}
