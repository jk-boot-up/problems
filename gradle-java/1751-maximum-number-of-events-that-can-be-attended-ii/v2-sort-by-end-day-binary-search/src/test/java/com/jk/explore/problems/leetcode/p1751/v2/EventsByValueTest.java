package com.jk.explore.problems.leetcode.p1751.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EventsByValueTest {

    private final EventsByValue solution = new EventsByValue();

    @Test
    void examples() {
        assertEquals(7, solution.maxValue(new int[][]{{1, 2, 4}, {3, 4, 3}, {2, 3, 1}}, 2));
        assertEquals(10, solution.maxValue(new int[][]{{1, 2, 4}, {3, 4, 3}, {2, 3, 10}}, 2));
        assertEquals(9, solution.maxValue(new int[][]{{1, 1, 1}, {2, 2, 2}, {3, 3, 3}, {4, 4, 4}}, 3));
        assertEquals(5, solution.maxValue(new int[][]{{1, 3, 5}, {3, 5, 4}}, 2));
    }
}
