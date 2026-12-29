package com.jk.explore.problems.leetcode.p2050.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ParallelCoursesIIITest {

    private final ParallelCoursesIII solution = new ParallelCoursesIII();

    @Test
    void examples() {
        assertEquals(8, solution.minimumTime(3, new int[][]{{1, 3}, {2, 3}}, new int[]{3, 2, 5}));
        assertEquals(12, solution.minimumTime(5, new int[][]{{1, 5}, {2, 5}, {3, 5}, {3, 4}, {4, 5}}, new int[]{1, 2, 3, 4, 5}));
        assertEquals(7, solution.minimumTime(1, new int[][]{}, new int[]{7}));
    }
}
