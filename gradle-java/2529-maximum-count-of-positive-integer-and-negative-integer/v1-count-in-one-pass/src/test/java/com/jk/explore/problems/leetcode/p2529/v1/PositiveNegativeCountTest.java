package com.jk.explore.problems.leetcode.p2529.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PositiveNegativeCountTest {

    private final PositiveNegativeCount solution = new PositiveNegativeCount();

    @Test
    void examples() {
        assertEquals(3, solution.maximumCount(new int[]{-2, -1, -1, 1, 2, 3}));
        assertEquals(3, solution.maximumCount(new int[]{-3, -2, -1, 0, 0, 1, 2}));
        assertEquals(4, solution.maximumCount(new int[]{5, 20, 66, 1314}));
        assertEquals(0, solution.maximumCount(new int[]{0, 0}));
    }
}
