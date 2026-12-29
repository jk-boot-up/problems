package com.jk.explore.problems.leetcode.p2169.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OperationsToZeroTest {

    private final OperationsToZero solution = new OperationsToZero();

    @Test
    void examples() {
        assertEquals(3, solution.countOperations(2, 3));
        assertEquals(1, solution.countOperations(10, 10));
        assertEquals(0, solution.countOperations(0, 5));
        assertEquals(100000, solution.countOperations(100000, 1));
    }
}
