package com.jk.explore.problems.leetcode.p2333.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinSumSquaredDifferenceTest {

    private final MinSumSquaredDifference solution = new MinSumSquaredDifference();

    @Test
    void examples() {
        assertEquals(579L, solution.minSumSquareDiff(new int[]{1, 2, 3, 4}, new int[]{2, 10, 20, 19}, 0, 0));
        assertEquals(43L, solution.minSumSquareDiff(new int[]{1, 4, 10, 12}, new int[]{5, 8, 6, 9}, 1, 1));
        assertEquals(0L, solution.minSumSquareDiff(new int[]{1, 2}, new int[]{5, 5}, 1000000000, 1000000000));
        assertEquals(9999800001L, solution.minSumSquareDiff(new int[]{100000}, new int[]{0}, 1, 0));
    }
}
