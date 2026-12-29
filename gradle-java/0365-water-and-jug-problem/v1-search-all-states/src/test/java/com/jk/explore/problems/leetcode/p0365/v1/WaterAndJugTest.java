package com.jk.explore.problems.leetcode.p0365.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WaterAndJugTest {

    private final WaterAndJug solution = new WaterAndJug();

    @Test
    void examples() {
        assertTrue(solution.canMeasureWater(3, 5, 4));
        assertFalse(solution.canMeasureWater(2, 6, 5));
        assertTrue(solution.canMeasureWater(1, 2, 3));
        assertFalse(solution.canMeasureWater(1, 2, 4));
    }
}
