package com.jk.explore.problems.leetcode.p1345.v1;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class JumpToEqualValues {

    public int minJumps(int[] arr) {
        int n = arr.length;
        int[] steps = new int[n];
        Arrays.fill(steps, -1);
        steps[0] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (steps[n - 1] < 0) {
            int i = queue.poll();
            for (int j = 0; j < n; j++) {
                if (steps[j] >= 0 || arr[j] != arr[i] && Math.abs(i - j) != 1) continue;
                steps[j] = steps[i] + 1;
                queue.add(j);
            }
        }
        return steps[n - 1];
    }
}
