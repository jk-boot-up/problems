package com.jk.explore.problems.leetcode.p2094.v2;

import java.util.ArrayList;
import java.util.List;

public class ThreeDigitEven {

    public int[] findEvenNumbers(int[] digits) {
        int[] count = new int[10];
        for (int d : digits) count[d]++;
        List<Integer> out = new ArrayList<>();
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            count[a]--;
            count[b]--;
            count[c]--;
            if (count[a] >= 0 && count[b] >= 0 && count[c] >= 0) out.add(x);
            count[a]++;
            count[b]++;
            count[c]++;
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
