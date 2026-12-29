package com.jk.explore.problems.leetcode.p0962.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumWidthRampTest {

    private final MaximumWidthRamp solution = new MaximumWidthRamp();

    @Test
    void examples() {
        assertEquals(4, solution.maxWidthRamp(new int[]{6, 0, 8, 2, 1, 5}));
        assertEquals(7, solution.maxWidthRamp(new int[]{9, 8, 1, 0, 1, 9, 4, 0, 4, 1}));
        assertEquals(0, solution.maxWidthRamp(new int[]{3, 2, 1}));
        assertEquals(1, solution.maxWidthRamp(new int[]{2, 2}));
    }
}
