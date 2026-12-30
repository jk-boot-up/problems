package com.jk.explore.problems.leetcode.p1696.v2;

import java.util.PriorityQueue;

public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        PriorityQueue<int[]> best = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        int score = nums[0];
        best.add(new int[]{score, 0});
        for (int i = 1; i < nums.length; i++) {
            while (best.peek()[1] < i - k) best.poll();
            score = best.peek()[0] + nums[i];
            best.add(new int[]{score, i});
        }
        return score;
    }
}
