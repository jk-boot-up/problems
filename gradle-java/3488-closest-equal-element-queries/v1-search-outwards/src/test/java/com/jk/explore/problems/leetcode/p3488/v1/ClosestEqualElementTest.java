package com.jk.explore.problems.leetcode.p3488.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ClosestEqualElementTest {

    private final ClosestEqualElement solution = new ClosestEqualElement();

    @Test
    void examples() {
        assertEquals(List.of(2, -1, 3), solution.solveQueries(new int[]{1, 3, 1, 4, 1, 3, 2}, new int[]{0, 3, 5}));
        assertEquals(List.of(-1, -1, -1, -1), solution.solveQueries(new int[]{1, 2, 3, 4}, new int[]{0, 1, 2, 3}));
        assertEquals(List.of(1, 1), solution.solveQueries(new int[]{6, 6}, new int[]{0, 1}));
        assertEquals(List.of(1), solution.solveQueries(new int[]{5, 2, 3, 5}, new int[]{3}));
    }
}
