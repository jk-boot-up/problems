package com.jk.explore.problems.leetcode.p0781.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RabbitsInForestTest {

    private final RabbitsInForest solution = new RabbitsInForest();

    @Test
    void examples() {
        assertEquals(5, solution.numRabbits(new int[]{1, 1, 2}));
        assertEquals(11, solution.numRabbits(new int[]{10, 10, 10}));
        assertEquals(5, solution.numRabbits(new int[]{1, 0, 1, 0, 0}));
        assertEquals(11, solution.numRabbits(new int[]{2, 2, 2, 2, 2, 2, 2, 1, 1}));
    }
}
