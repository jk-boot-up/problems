package com.jk.explore.problems.leetcode.p2094.v1;

import java.util.TreeSet;

public class ThreeDigitEven {

    public int[] findEvenNumbers(int[] digits) {
        TreeSet<Integer> found = new TreeSet<>();
        int n = digits.length;
        for (int a = 0; a < n; a++) {
            for (int b = 0; b < n; b++) {
                for (int c = 0; c < n; c++) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.add(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return found.stream().mapToInt(Integer::intValue).toArray();
    }
}
