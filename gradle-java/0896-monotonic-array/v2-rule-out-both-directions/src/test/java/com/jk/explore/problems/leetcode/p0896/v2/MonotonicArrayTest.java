package com.jk.explore.problems.leetcode.p0896.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MonotonicArrayTest {

    private final MonotonicArray solution = new MonotonicArray();

    @Test
    void examples() {
        assertTrue(solution.isMonotonic(new int[]{1, 2, 2, 3}));
        assertTrue(solution.isMonotonic(new int[]{6, 5, 4, 4}));
        assertFalse(solution.isMonotonic(new int[]{1, 3, 2}));
        assertTrue(solution.isMonotonic(new int[]{4}));
    }
}
