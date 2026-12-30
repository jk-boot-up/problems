package com.jk.explore.problems.leetcode.p0991.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class BrokenCalculator {

    public int brokenCalc(int startValue, int target) {
        int limit = Math.max(startValue, 2 * target);
        boolean[] seen = new boolean[limit + 1];
        Deque<Integer> queue = new ArrayDeque<>(List.of(startValue));
        seen[startValue] = true;
        for (int steps = 0; ; steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int x = queue.poll();
                if (x == target) return steps;
                for (int y : new int[]{2 * x, x - 1}) {
                    if (y < 1 || y > limit || seen[y]) continue;
                    seen[y] = true;
                    queue.add(y);
                }
            }
        }
    }
}
