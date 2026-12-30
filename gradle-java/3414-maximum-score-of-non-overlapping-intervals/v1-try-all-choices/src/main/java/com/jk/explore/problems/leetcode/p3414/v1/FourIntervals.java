package com.jk.explore.problems.leetcode.p3414.v1;

import java.util.ArrayList;
import java.util.List;

public class FourIntervals {

    private long bestWeight;
    private int[] best;

    public int[] maximumWeight(List<List<Integer>> intervals) {
        bestWeight = 0;
        best = new int[0];
        choose(intervals, 0, new ArrayList<>(), 0);
        return best;
    }

    private void choose(List<List<Integer>> intervals, int from, List<Integer> picks, long weight) {
        if (weight > bestWeight) {
            bestWeight = weight;
            best = picks.stream().mapToInt(Integer::intValue).toArray();
        }
        if (picks.size() == 4) return;
        for (int i = from; i < intervals.size(); i++) {
            List<Integer> next = intervals.get(i);
            boolean free = true;
            for (int p : picks) free &= intervals.get(p).get(1) < next.get(0) || next.get(1) < intervals.get(p).get(0);
            if (!free) continue;
            picks.add(i);
            choose(intervals, i + 1, picks, weight + next.get(2));
            picks.removeLast();
        }
    }
}
