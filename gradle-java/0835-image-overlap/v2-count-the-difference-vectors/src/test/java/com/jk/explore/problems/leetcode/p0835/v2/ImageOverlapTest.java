package com.jk.explore.problems.leetcode.p0835.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ImageOverlapTest {

    private final ImageOverlap solution = new ImageOverlap();

    @Test
    void examples() {
        assertEquals(3, solution.largestOverlap(new int[][]{{1, 1, 0}, {0, 1, 0}, {0, 1, 0}}, new int[][]{{0, 0, 0}, {0, 1, 1}, {0, 0, 1}}));
        assertEquals(1, solution.largestOverlap(new int[][]{{1}}, new int[][]{{1}}));
        assertEquals(0, solution.largestOverlap(new int[][]{{0}}, new int[][]{{0}}));
        assertEquals(2, solution.largestOverlap(new int[][]{{1, 0, 0}, {0, 0, 0}, {0, 1, 0}}, new int[][]{{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
    }
}
