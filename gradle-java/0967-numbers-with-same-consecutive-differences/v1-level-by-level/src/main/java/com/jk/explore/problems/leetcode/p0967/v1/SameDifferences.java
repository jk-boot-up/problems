package com.jk.explore.problems.leetcode.p0967.v1;

import java.util.ArrayList;
import java.util.List;

public class SameDifferences {

    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> level = List.of(1, 2, 3, 4, 5, 6, 7, 8, 9);
        for (int length = 2; length <= n; length++) {
            List<Integer> next = new ArrayList<>();
            for (int number : level) {
                int last = number % 10;
                if (last >= k) next.add(10 * number + last - k);
                if (k > 0 && last + k <= 9) next.add(10 * number + last + k);
            }
            level = next;
        }
        return level.stream().mapToInt(Integer::intValue).toArray();
    }
}
