package com.jk.explore.problems.leetcode.p1823.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class CircularGameWinner {

    public int findTheWinner(int n, int k) {
        Deque<Integer> circle = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) circle.add(i);
        while (circle.size() > 1) {
            for (int i = 1; i < k; i++) circle.add(circle.poll());
            circle.poll();
        }
        return circle.peek();
    }
}
