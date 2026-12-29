package com.jk.explore.problems.leetcode.p2439.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimizeMaximumTest {

    private final MinimizeMaximum solution = new MinimizeMaximum();

    @Test
    void examples() {
        assertEquals(5, solution.minimizeArrayValue(new int[]{3, 7, 1, 6}));
        assertEquals(10, solution.minimizeArrayValue(new int[]{10, 1}));
        assertEquals(1000000000, solution.minimizeArrayValue(new int[]{1000000000, 1000000000, 1000000000}));
        assertEquals(3, solution.minimizeArrayValue(new int[]{0, 0, 8}));
    }
}
