package com.jk.explore.problems.leetcode.p1502.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ArithmeticProgressionTest {

    private final ArithmeticProgression solution = new ArithmeticProgression();

    @Test
    void examples() {
        assertTrue(solution.canMakeArithmeticProgression(new int[]{3, 5, 1}));
        assertFalse(solution.canMakeArithmeticProgression(new int[]{1, 2, 4}));
        assertTrue(solution.canMakeArithmeticProgression(new int[]{7, 7, 7}));
        assertFalse(solution.canMakeArithmeticProgression(new int[]{1, 3, 3, 7}));
        assertTrue(solution.canMakeArithmeticProgression(new int[]{20, -10, 0, 10, -20}));
    }
}
