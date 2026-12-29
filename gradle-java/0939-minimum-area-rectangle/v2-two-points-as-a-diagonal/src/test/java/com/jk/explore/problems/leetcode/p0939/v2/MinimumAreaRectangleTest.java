package com.jk.explore.problems.leetcode.p0939.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumAreaRectangleTest {

    private final MinimumAreaRectangle solution = new MinimumAreaRectangle();

    @Test
    void examples() {
        assertEquals(4, solution.minAreaRect(new int[][]{{1, 1}, {1, 3}, {3, 1}, {3, 3}, {2, 2}}));
        assertEquals(2, solution.minAreaRect(new int[][]{{1, 1}, {1, 3}, {3, 1}, {3, 3}, {4, 1}, {4, 3}}));
        assertEquals(0, solution.minAreaRect(new int[][]{{0, 0}, {1, 1}, {2, 2}}));
        assertEquals(1600000000, solution.minAreaRect(new int[][]{{0, 0}, {0, 40000}, {40000, 0}, {40000, 40000}}));
    }
}
