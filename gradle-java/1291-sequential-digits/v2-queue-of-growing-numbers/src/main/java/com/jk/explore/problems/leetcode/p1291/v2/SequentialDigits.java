package com.jk.explore.problems.leetcode.p1291.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class SequentialDigits {

    public List<Integer> sequentialDigits(int low, int high) {
        List<Integer> out = new ArrayList<>();
        Deque<Integer> queue = new ArrayDeque<>(List.of(1, 2, 3, 4, 5, 6, 7, 8, 9));
        while (!queue.isEmpty()) {
            int x = queue.poll(), last = x % 10;
            if (x >= low && x <= high) out.add(x);
            if (last < 9) queue.add(10 * x + last + 1);
        }
        return out;
    }
}
