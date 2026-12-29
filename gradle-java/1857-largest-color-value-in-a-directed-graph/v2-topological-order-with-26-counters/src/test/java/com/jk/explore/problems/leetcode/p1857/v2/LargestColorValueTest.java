package com.jk.explore.problems.leetcode.p1857.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestColorValueTest {

    private final LargestColorValue solution = new LargestColorValue();

    @Test
    void examples() {
        assertEquals(3, solution.largestPathValue("abaca", new int[][]{{0, 1}, {0, 2}, {2, 3}, {3, 4}}));
        assertEquals(-1, solution.largestPathValue("a", new int[][]{{0, 0}}));
        assertEquals(1, solution.largestPathValue("abc", new int[][]{}));
        assertEquals(2, solution.largestPathValue("aabb", new int[][]{{0, 2}, {1, 2}, {2, 3}}));
        assertEquals(-1, solution.largestPathValue("aaaa", new int[][]{{0, 1}, {1, 2}, {2, 1}, {2, 3}}));
    }
}
