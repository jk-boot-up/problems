package com.jk.explore.problems.leetcode.p2768.v2;

import java.util.*;

public class CountBlackBlocks {

    public long[] countBlackBlocks(int m, int n, int[][] coordinates) {
        MyHashMap<Long, Integer> black = new MyHashMap<>();
        for (int[] c : coordinates)
            for (int x = Math.max(0, c[0] - 1); x <= Math.min(c[0], m - 2); x++)
                for (int y = Math.max(0, c[1] - 1); y <= Math.min(c[1], n - 2); y++) black.merge((long) x * n + y, 1, Integer::sum);
        long[] blocks = new long[5];
        blocks[0] = (m - 1L) * (n - 1) - black.size();
        for (int count : black.values()) blocks[count]++;
        return blocks;
    }
}
