package com.jk.explore.problems.leetcode.p0462.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EqualElementsByStepsTest {

    private final EqualElementsBySteps solution = new EqualElementsBySteps();

    @Test
    void examples() {
        assertEquals(2, solution.minMoves2(new int[]{1, 2, 3}));
        assertEquals(16, solution.minMoves2(new int[]{1, 10, 2, 9}));
        assertEquals(0, solution.minMoves2(new int[]{5}));
        assertEquals(14, solution.minMoves2(new int[]{1, 0, 0, 8, 6}));
    }
}
