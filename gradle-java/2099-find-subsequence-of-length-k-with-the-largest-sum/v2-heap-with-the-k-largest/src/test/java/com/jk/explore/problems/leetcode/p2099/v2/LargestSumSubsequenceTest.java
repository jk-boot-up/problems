package com.jk.explore.problems.leetcode.p2099.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestSumSubsequenceTest {

    private final LargestSumSubsequence solution = new LargestSumSubsequence();

    private void check(int sum, int[] nums, int k) {
        int[] out = solution.maxSubsequence(nums, k);
        assertEquals(k, out.length);
        int at = 0, total = 0;
        for (int x : nums) if (at < k && out[at] == x) total += out[at++];
        assertEquals(k, at);
        assertEquals(sum, total);
    }

    @Test
    void examples() {
        check(6, new int[]{2, 1, 3, 3}, 2);
        check(6, new int[]{-1, -2, 3, 4}, 3);
        check(7, new int[]{3, 4, 3, 3}, 2);
        check(-1, new int[]{-1}, 1);
    }
}
