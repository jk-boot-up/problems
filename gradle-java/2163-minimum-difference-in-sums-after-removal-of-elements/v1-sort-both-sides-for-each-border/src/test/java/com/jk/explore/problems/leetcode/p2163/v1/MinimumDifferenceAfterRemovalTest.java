package com.jk.explore.problems.leetcode.p2163.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumDifferenceAfterRemovalTest {

    private final MinimumDifferenceAfterRemoval solution = new MinimumDifferenceAfterRemoval();

    @Test
    void examples() {
        assertEquals(-1L, solution.minimumDifference(new int[]{3, 1, 2}));
        assertEquals(1L, solution.minimumDifference(new int[]{7, 9, 5, 8, 1, 3}));
        assertEquals(-18L, solution.minimumDifference(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9}));
    }
}
