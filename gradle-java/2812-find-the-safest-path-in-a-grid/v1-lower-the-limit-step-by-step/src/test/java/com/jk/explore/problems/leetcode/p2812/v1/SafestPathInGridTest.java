package com.jk.explore.problems.leetcode.p2812.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class SafestPathInGridTest {

    private final SafestPathInGrid solution = new SafestPathInGrid();

    @Test
    void examples() {
        assertEquals(0, solution.maximumSafenessFactor(List.of(List.of(1, 0, 0), List.of(0, 0, 0), List.of(0, 0, 1))));
        assertEquals(2, solution.maximumSafenessFactor(List.of(List.of(0, 0, 1), List.of(0, 0, 0), List.of(0, 0, 0))));
        assertEquals(2, solution.maximumSafenessFactor(List.of(List.of(0, 0, 0, 1), List.of(0, 0, 0, 0), List.of(0, 0, 0, 0), List.of(1, 0, 0, 0))));
        assertEquals(0, solution.maximumSafenessFactor(List.of(List.of(1))));
    }
}
