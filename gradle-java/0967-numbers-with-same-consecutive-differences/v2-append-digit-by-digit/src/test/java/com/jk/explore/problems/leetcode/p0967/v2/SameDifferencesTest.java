package com.jk.explore.problems.leetcode.p0967.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.*;

class SameDifferencesTest {

    private final SameDifferences solution = new SameDifferences();

    private int[] sorted(int[] a) {
        Arrays.sort(a);
        return a;
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{181, 292, 707, 818, 929}, sorted(solution.numsSameConsecDiff(3, 7)));
        assertArrayEquals(new int[]{10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98}, sorted(solution.numsSameConsecDiff(2, 1)));
        assertArrayEquals(new int[]{11, 22, 33, 44, 55, 66, 77, 88, 99}, sorted(solution.numsSameConsecDiff(2, 0)));
        assertArrayEquals(new int[]{90}, sorted(solution.numsSameConsecDiff(2, 9)));
    }
}
