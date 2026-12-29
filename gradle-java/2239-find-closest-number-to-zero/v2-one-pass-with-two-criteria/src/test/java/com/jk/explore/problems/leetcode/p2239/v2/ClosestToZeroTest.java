package com.jk.explore.problems.leetcode.p2239.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClosestToZeroTest {

    private final ClosestToZero solution = new ClosestToZero();

    @Test
    void examples() {
        assertEquals(1, solution.findClosestNumber(new int[]{-4, -2, 1, 4, 8}));
        assertEquals(1, solution.findClosestNumber(new int[]{2, -1, 1}));
        assertEquals(-3, solution.findClosestNumber(new int[]{-3, 5, -7}));
    }
}
