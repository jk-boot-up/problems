package com.jk.explore.problems.leetcode.p0967.v2;

import java.util.ArrayList;
import java.util.List;

public class SameDifferences {

    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> out = new ArrayList<>();
        for (int first = 1; first <= 9; first++) extend(first, n - 1, k, out);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }

    private void extend(int number, int left, int k, List<Integer> out) {
        if (left == 0) {
            out.add(number);
            return;
        }
        int last = number % 10;
        if (last - k >= 0) extend(10 * number + last - k, left - 1, k, out);
        if (k > 0 && last + k <= 9) extend(10 * number + last + k, left - 1, k, out);
    }
}
