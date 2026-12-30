package com.jk.explore.problems.leetcode.p3507.v1;

import java.util.ArrayList;
import java.util.List;

public class PairRemoval {

    public int minimumPairRemoval(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        for (int operations = 0; ; operations++) {
            boolean sorted = true;
            int best = 0;
            for (int i = 0; i + 1 < list.size(); i++) {
                sorted &= list.get(i) <= list.get(i + 1);
                if (list.get(i) + list.get(i + 1) < list.get(best) + list.get(best + 1)) best = i;
            }
            if (sorted) return operations;
            list.set(best, list.get(best) + list.remove(best + 1));
        }
    }
}
