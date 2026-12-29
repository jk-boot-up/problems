package com.jk.explore.problems.leetcode.p3494.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BrewPotionsTest {

    private final BrewPotions solution = new BrewPotions();

    @Test
    void examples() {
        assertEquals(110L, solution.minTime(new int[]{1, 5, 2, 4}, new int[]{5, 1, 4, 2}));
        assertEquals(5L, solution.minTime(new int[]{1, 1, 1}, new int[]{1, 1, 1}));
        assertEquals(21L, solution.minTime(new int[]{1, 2, 3, 4}, new int[]{1, 2}));
        assertEquals(25000000L, solution.minTime(new int[]{5000}, new int[]{5000}));
    }
}
