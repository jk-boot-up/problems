package com.jk.explore.problems.leetcode.p1413.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumStartValueTest {

    private final MinimumStartValue solution = new MinimumStartValue();

    @Test
    void examples() {
        assertEquals(5, solution.minStartValue(new int[]{-3, 2, -3, 4, 2}));
        assertEquals(1, solution.minStartValue(new int[]{1, 2}));
        assertEquals(5, solution.minStartValue(new int[]{1, -2, -3}));
    }
}
