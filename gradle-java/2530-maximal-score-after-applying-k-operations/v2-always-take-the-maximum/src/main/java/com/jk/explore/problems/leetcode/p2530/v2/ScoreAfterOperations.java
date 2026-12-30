package com.jk.explore.problems.leetcode.p2530.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class ScoreAfterOperations {

    public long maxKelements(int[] nums, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : nums) heap.add(x);
        long score = 0;
        while (k-- > 0) {
            int x = heap.poll();
            score += x;
            heap.add((x + 2) / 3);
        }
        return score;
    }
}
