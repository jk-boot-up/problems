package com.jk.explore.problems.leetcode.p2251.v3;

import java.util.Arrays;

public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        int n = flowers.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = flowers[i][0];
            ends[i] = flowers[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++) answer[j] = below(starts, people[j] + 1) - below(ends, people[j]);
        return answer;
    }

    /** How many values are smaller than x. */
    private int below(int[] sorted, int x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (sorted[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
