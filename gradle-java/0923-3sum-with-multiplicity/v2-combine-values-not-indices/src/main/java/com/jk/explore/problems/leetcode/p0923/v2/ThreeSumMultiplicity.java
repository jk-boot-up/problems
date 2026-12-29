package com.jk.explore.problems.leetcode.p0923.v2;

import java.util.*;

public class ThreeSumMultiplicity {

    public int threeSumMulti(int[] arr, int target) {
        long[] count = new long[101];
        for (int a : arr) count[a]++;
        long total = 0;
        for (int x = 0; x <= 100; x++) {
            for (int y = x; y <= 100; y++) {
                int z = target - x - y;
                if (z < y || z > 100) continue;
                if (x == z) total += count[x] * (count[x] - 1) * (count[x] - 2) / 6;
                else if (x == y) total += count[x] * (count[x] - 1) / 2 * count[z];
                else if (y == z) total += count[x] * (count[y] * (count[y] - 1) / 2);
                else total += count[x] * count[y] * count[z];
            }
        }
        return (int) (total % 1_000_000_007);
    }
}
