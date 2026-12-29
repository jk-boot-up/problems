package com.jk.explore.problems.leetcode.p0945.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class IncrementToUniqueTest {

    private final IncrementToUnique solution = new IncrementToUnique();

    @Test
    void examples() {
        assertEquals(1, solution.minIncrementForUnique(new int[]{1, 2, 2}));
        assertEquals(6, solution.minIncrementForUnique(new int[]{3, 2, 1, 2, 1, 7}));
        assertEquals(0, solution.minIncrementForUnique(new int[]{5}));
        assertEquals(6, solution.minIncrementForUnique(new int[]{4, 4, 4, 4}));
    }
}
