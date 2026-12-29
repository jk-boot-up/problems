package com.jk.explore.problems.leetcode.p0593.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidSquareTest {

    private final ValidSquare solution = new ValidSquare();

    @Test
    void examples() {
        assertTrue(solution.validSquare(new int[]{0, 0}, new int[]{1, 1}, new int[]{1, 0}, new int[]{0, 1}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{1, 1}, new int[]{1, 0}, new int[]{0, 12}));
        assertTrue(solution.validSquare(new int[]{1, 0}, new int[]{-1, 0}, new int[]{0, 1}, new int[]{0, -1}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{0, 0}, new int[]{0, 0}, new int[]{0, 0}));
        assertFalse(solution.validSquare(new int[]{0, 0}, new int[]{2, 1}, new int[]{4, 0}, new int[]{2, -1}));
    }
}
