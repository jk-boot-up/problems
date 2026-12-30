package com.jk.explore.problems.leetcode.p0740.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.TreeMap;

public class DeleteAndEarn {

    public int deleteAndEarn(int[] nums) {
        TreeMap<Integer, Integer> points = new TreeMap<>();
        for (int x : nums) points.merge(x, x, Integer::sum);
        return best(new ArrayList<>(points.keySet()), points, 0);
    }

    private int best(List<Integer> values, TreeMap<Integer, Integer> points, int i) {
        if (i >= values.size()) return 0;
        boolean neighbour = i + 1 < values.size() && values.get(i + 1) == values.get(i) + 1;
        int take = points.get(values.get(i)) + best(values, points, neighbour ? i + 2 : i + 1);
        return Math.max(take, best(values, points, i + 1));
    }
}
