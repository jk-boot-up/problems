package com.jk.explore.problems.leetcode.p0888.v1;

import java.util.*;

public class FairCandySwap {

    public int[] fairCandySwap(int[] aliceSizes, int[] bobSizes) {
        int difference = 0;
        for (int y : bobSizes) difference += y;
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            for (int y : bobSizes) if (2 * (y - x) == difference) return new int[]{x, y};
        throw new IllegalArgumentException("no fair swap");
    }
}
