package com.jk.explore.problems.leetcode.p0888.v2;

import java.util.*;

public class FairCandySwap {

    public int[] fairCandySwap(int[] aliceSizes, int[] bobSizes) {
        int difference = 0;
        MyHashSet<Integer> bob = new MyHashSet<>();
        for (int y : bobSizes) {
            difference += y;
            bob.add(y);
        }
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes) if (bob.contains(x + difference / 2)) return new int[]{x, x + difference / 2};
        throw new IllegalArgumentException("no fair swap");
    }
}
