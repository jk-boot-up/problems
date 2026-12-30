package com.jk.explore.problems.leetcode.p3414.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

public class FourIntervals {

    private record Choice(long weight, int[] picks) {
        Choice add(int index, int w) {
            int[] more = Arrays.copyOf(picks, picks.length + 1);
            more[picks.length] = index;
            Arrays.sort(more);
            return new Choice(weight + w, more);
        }

        boolean beats(Choice o) {
            return weight != o.weight ? weight > o.weight : Arrays.compare(picks, o.picks) < 0;
        }
    }

    public int[] maximumWeight(List<List<Integer>> intervals) {
        int n = intervals.size();
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> intervals.get(i).get(1)));
        Choice[][] best = new Choice[5][n + 1];
        for (Choice[] row : best) Arrays.fill(row, new Choice(0, new int[0]));
        for (int i = 0; i < n; i++) {
            List<Integer> interval = intervals.get(order[i]);
            int lo = 0, hi = i; // number of intervals that end before this one starts
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (intervals.get(order[mid]).get(1) < interval.get(0)) lo = mid + 1;
                else hi = mid;
            }
            for (int c = 1; c <= 4; c++) {
                Choice take = best[c - 1][lo].add(order[i], interval.get(2));
                best[c][i + 1] = take.beats(best[c][i]) ? take : best[c][i];
            }
        }
        return best[4][n].picks;
    }
}
