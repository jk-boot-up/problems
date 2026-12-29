package com.jk.explore.problems.leetcode.p2768.v1;

import java.util.*;

public class CountBlackBlocks {

    public long[] countBlackBlocks(int m, int n, int[][] coordinates) {
        MyHashSet<Long> black = new MyHashSet<>();
        for (int[] c : coordinates) black.add((long) c[0] * n + c[1]);
        long[] blocks = new long[5];
        for (int x = 0; x < m - 1; x++) {
            for (int y = 0; y < n - 1; y++) {
                int count = 0;
                for (int k = 0; k < 4; k++) if (black.contains((long) (x + k / 2) * n + y + k % 2)) count++;
                blocks[count]++;
            }
        }
        return blocks;
    }
}
