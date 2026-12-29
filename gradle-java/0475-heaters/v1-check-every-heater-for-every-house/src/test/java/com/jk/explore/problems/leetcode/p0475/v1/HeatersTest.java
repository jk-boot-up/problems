package com.jk.explore.problems.leetcode.p0475.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HeatersTest {

    private final Heaters solution = new Heaters();

    @Test
    void examples() {
        assertEquals(1, solution.findRadius(new int[]{1, 2, 3}, new int[]{2}));
        assertEquals(1, solution.findRadius(new int[]{1, 2, 3, 4}, new int[]{1, 4}));
        assertEquals(3, solution.findRadius(new int[]{1, 5}, new int[]{2}));
        assertEquals(0, solution.findRadius(new int[]{1, 2, 3}, new int[]{3, 2, 1}));
        assertEquals(9, solution.findRadius(new int[]{1, 10}, new int[]{10}));
    }
}
