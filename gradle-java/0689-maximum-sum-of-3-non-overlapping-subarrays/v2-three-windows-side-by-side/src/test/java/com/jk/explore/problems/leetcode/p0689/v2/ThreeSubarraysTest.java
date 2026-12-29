package com.jk.explore.problems.leetcode.p0689.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThreeSubarraysTest {

    private final ThreeSubarrays solution = new ThreeSubarrays();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 3, 5}, solution.maxSumOfThreeSubarrays(new int[]{1, 2, 1, 2, 6, 7, 5, 1}, 2));
        assertArrayEquals(new int[]{0, 2, 4}, solution.maxSumOfThreeSubarrays(new int[]{1, 2, 1, 2, 1, 2, 1, 2, 1}, 2));
        assertArrayEquals(new int[]{1, 3, 4}, solution.maxSumOfThreeSubarrays(new int[]{1, 9, 2, 8, 7}, 1));
    }
}
