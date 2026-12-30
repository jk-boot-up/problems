package com.jk.explore.problems.leetcode.p1306.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class JumpGameThree {

    public boolean canReach(int[] arr, int start) {
        boolean[] seen = new boolean[arr.length];
        Deque<Integer> queue = new ArrayDeque<>();
        queue.add(start);
        seen[start] = true;
        while (!queue.isEmpty()) {
            int i = queue.poll();
            if (arr[i] == 0) return true;
            for (int next : new int[]{i - arr[i], i + arr[i]}) {
                if (next < 0 || next >= arr.length || seen[next]) continue;
                seen[next] = true;
                queue.add(next);
            }
        }
        return false;
    }
}
