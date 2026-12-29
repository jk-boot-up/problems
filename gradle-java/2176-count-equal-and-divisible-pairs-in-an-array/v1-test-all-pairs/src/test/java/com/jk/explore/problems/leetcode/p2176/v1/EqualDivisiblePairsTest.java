package com.jk.explore.problems.leetcode.p2176.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EqualDivisiblePairsTest {

    private final EqualDivisiblePairs solution = new EqualDivisiblePairs();

    @Test
    void examples() {
        assertEquals(4, solution.countPairs(new int[]{3, 1, 2, 2, 2, 1, 3}, 2));
        assertEquals(0, solution.countPairs(new int[]{1, 2, 3, 4}, 1));
        assertEquals(6, solution.countPairs(new int[]{5, 5, 5, 5}, 1));
        assertEquals(15, solution.countPairs(new int[]{7, 7, 7, 7, 7, 7, 7, 7}, 6));
    }
}
