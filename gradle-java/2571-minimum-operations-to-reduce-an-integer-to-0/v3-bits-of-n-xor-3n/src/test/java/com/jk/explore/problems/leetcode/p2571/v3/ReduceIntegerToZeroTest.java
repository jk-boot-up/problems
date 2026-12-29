package com.jk.explore.problems.leetcode.p2571.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReduceIntegerToZeroTest {

    private final ReduceIntegerToZero solution = new ReduceIntegerToZero();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(39));
        assertEquals(3, solution.minOperations(54));
        assertEquals(1, solution.minOperations(64));
        assertEquals(2, solution.minOperations(7));
    }
}
