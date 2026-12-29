package com.jk.explore.problems.leetcode.p2009.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MakeArrayContinuousTest {

    private final MakeArrayContinuous solution = new MakeArrayContinuous();

    @Test
    void examples() {
        assertEquals(0, solution.minOperations(new int[]{4, 2, 5, 3}));
        assertEquals(1, solution.minOperations(new int[]{1, 2, 3, 5, 6}));
        assertEquals(3, solution.minOperations(new int[]{1, 10, 100, 1000}));
        assertEquals(2, solution.minOperations(new int[]{7, 7, 7}));
        assertEquals(0, solution.minOperations(new int[]{5}));
    }
}
