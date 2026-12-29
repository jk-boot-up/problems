package com.jk.explore.problems.leetcode.p0396.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RotateFunctionTest {

    private final RotateFunction solution = new RotateFunction();

    @Test
    void examples() {
        assertEquals(26, solution.maxRotateFunction(new int[]{4, 3, 2, 6}));
        assertEquals(0, solution.maxRotateFunction(new int[]{100}));
        assertEquals(-1, solution.maxRotateFunction(new int[]{-1, -2}));
        assertEquals(330, solution.maxRotateFunction(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    }
}
