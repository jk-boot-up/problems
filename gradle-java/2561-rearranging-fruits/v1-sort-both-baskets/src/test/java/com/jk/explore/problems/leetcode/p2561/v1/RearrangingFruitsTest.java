package com.jk.explore.problems.leetcode.p2561.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RearrangingFruitsTest {

    private final RearrangingFruits solution = new RearrangingFruits();

    @Test
    void examples() {
        assertEquals(1L, solution.minCost(new int[]{4, 2, 2, 2}, new int[]{1, 4, 1, 2}));
        assertEquals(-1L, solution.minCost(new int[]{2, 3, 4, 1}, new int[]{3, 2, 5, 1}));
        assertEquals(0L, solution.minCost(new int[]{5}, new int[]{5}));
        assertEquals(4L, solution.minCost(new int[]{1, 1, 8, 8, 9, 9}, new int[]{1, 1, 7, 7, 6, 6}));
    }
}
