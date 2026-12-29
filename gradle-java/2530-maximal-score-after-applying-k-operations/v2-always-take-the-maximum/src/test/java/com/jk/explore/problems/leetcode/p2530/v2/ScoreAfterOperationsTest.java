package com.jk.explore.problems.leetcode.p2530.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ScoreAfterOperationsTest {

    private final ScoreAfterOperations solution = new ScoreAfterOperations();

    @Test
    void examples() {
        assertEquals(50L, solution.maxKelements(new int[]{10, 10, 10, 10, 10}, 5));
        assertEquals(17L, solution.maxKelements(new int[]{1, 10, 3, 3, 3}, 3));
        assertEquals(7L, solution.maxKelements(new int[]{4}, 3));
    }
}
