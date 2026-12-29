package com.jk.explore.problems.leetcode.p1718.v2;

import java.util.*;

public class DistancedSequence {

    public int[] constructDistancedSequence(int n) {
        int[] sequence = new int[2 * n - 1];
        fill(sequence, new boolean[n + 1], 0);
        return sequence;
    }

    private boolean fill(int[] sequence, boolean[] used, int place) {
        while (place < sequence.length && sequence[place] != 0) place++;
        if (place == sequence.length) return true;
        for (int x = used.length - 1; x > 0; x--) {
            int partner = x == 1 ? place : place + x;
            if (used[x] || partner >= sequence.length || sequence[partner] != 0) continue;
            used[x] = true;
            sequence[place] = sequence[partner] = x;
            if (fill(sequence, used, place + 1)) return true;
            sequence[place] = sequence[partner] = 0;
            used[x] = false;
        }
        return false;
    }
}
