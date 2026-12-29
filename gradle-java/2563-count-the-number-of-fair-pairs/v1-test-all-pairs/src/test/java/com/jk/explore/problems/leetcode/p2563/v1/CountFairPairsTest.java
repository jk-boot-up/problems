package com.jk.explore.problems.leetcode.p2563.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountFairPairsTest {

    private final CountFairPairs solution = new CountFairPairs();

    @Test
    void examples() {
        assertEquals(6L, solution.countFairPairs(new int[]{0, 1, 7, 4, 4, 5}, 3, 6));
        assertEquals(1L, solution.countFairPairs(new int[]{1, 7, 9, 2, 5}, 11, 11));
        assertEquals(0L, solution.countFairPairs(new int[]{3}, 0, 10));
        assertEquals(3L, solution.countFairPairs(new int[]{-1, -1, -1}, -2, -2));
    }
}
