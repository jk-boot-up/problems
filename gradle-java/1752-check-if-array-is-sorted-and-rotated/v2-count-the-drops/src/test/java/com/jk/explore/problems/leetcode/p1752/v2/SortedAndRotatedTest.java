package com.jk.explore.problems.leetcode.p1752.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SortedAndRotatedTest {

    private final SortedAndRotated solution = new SortedAndRotated();

    @Test
    void examples() {
        assertTrue(solution.check(new int[]{3, 4, 5, 1, 2}));
        assertFalse(solution.check(new int[]{2, 1, 3, 4}));
        assertTrue(solution.check(new int[]{1, 2, 3}));
        assertTrue(solution.check(new int[]{1, 1, 1}));
        assertFalse(solution.check(new int[]{1, 3, 2, 4}));
    }
}
