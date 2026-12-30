package com.jk.explore.problems.leetcode.p0313.v1;

import java.util.List;
import java.util.PriorityQueue;

public class SuperUglyNumber {

    public int nthSuperUglyNumber(int n, int[] primes) {
        PriorityQueue<Long> heap = new PriorityQueue<>(List.of(1L));
        while (true) {
            long smallest = heap.poll();
            while (!heap.isEmpty() && heap.peek() == smallest) heap.poll();
            if (--n == 0) return (int) smallest;
            for (int prime : primes) heap.add(smallest * prime);
        }
    }
}
