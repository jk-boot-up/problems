package com.jk.explore.problems.leetcode.p0836.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RectangleOverlapTest {

    private final RectangleOverlap solution = new RectangleOverlap();

    @Test
    void examples() {
        assertTrue(solution.isRectangleOverlap(new int[]{0, 0, 2, 2}, new int[]{1, 1, 3, 3}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 1, 1}, new int[]{1, 0, 2, 1}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 1, 1}, new int[]{2, 2, 3, 3}));
        assertTrue(solution.isRectangleOverlap(new int[]{-1000000000, -1000000000, 1000000000, 1000000000}, new int[]{0, 0, 1, 1}));
        assertFalse(solution.isRectangleOverlap(new int[]{0, 0, 5, 1}, new int[]{1, 2, 3, 4}));
    }
}
