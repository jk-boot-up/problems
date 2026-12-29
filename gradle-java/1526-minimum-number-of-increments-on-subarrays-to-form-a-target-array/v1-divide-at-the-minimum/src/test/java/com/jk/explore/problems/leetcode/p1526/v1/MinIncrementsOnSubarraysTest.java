package com.jk.explore.problems.leetcode.p1526.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinIncrementsOnSubarraysTest {

    private final MinIncrementsOnSubarrays solution = new MinIncrementsOnSubarrays();

    @Test
    void examples() {
        assertEquals(3, solution.minNumberOperations(new int[]{1, 2, 3, 2, 1}));
        assertEquals(4, solution.minNumberOperations(new int[]{3, 1, 1, 2}));
        assertEquals(7, solution.minNumberOperations(new int[]{3, 1, 5, 4, 2}));
        assertEquals(1, solution.minNumberOperations(new int[]{1, 1, 1, 1}));
    }
}
