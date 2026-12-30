package com.jk.explore.problems.leetcode.p1718.v1;

import java.util.Arrays;

public class DistancedSequence {

    private int[] best;

    public int[] constructDistancedSequence(int n) {
        best = new int[2 * n - 1];
        place(new int[2 * n - 1], n);
        return best;
    }

    private void place(int[] sequence, int x) {
        if (x == 0) {
            if (Arrays.compare(sequence, best) > 0) best = sequence.clone();
            return;
        }
        int distance = x == 1 ? 0 : x;
        for (int i = 0; i + distance < sequence.length; i++) {
            if (sequence[i] != 0 || sequence[i + distance] != 0) continue;
            sequence[i] = sequence[i + distance] = x;
            place(sequence, x - 1);
            sequence[i] = sequence[i + distance] = 0;
        }
    }
}
