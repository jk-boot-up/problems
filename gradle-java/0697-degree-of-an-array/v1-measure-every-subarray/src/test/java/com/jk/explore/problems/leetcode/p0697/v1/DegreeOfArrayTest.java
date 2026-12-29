package com.jk.explore.problems.leetcode.p0697.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DegreeOfArrayTest {

    private final DegreeOfArray solution = new DegreeOfArray();

    @Test
    void examples() {
        assertEquals(2, solution.findShortestSubArray(new int[]{1, 2, 2, 3, 1}));
        assertEquals(6, solution.findShortestSubArray(new int[]{1, 2, 2, 3, 1, 4, 2}));
        assertEquals(1, solution.findShortestSubArray(new int[]{7}));
        assertEquals(1, solution.findShortestSubArray(new int[]{1, 2, 3}));
    }
}
