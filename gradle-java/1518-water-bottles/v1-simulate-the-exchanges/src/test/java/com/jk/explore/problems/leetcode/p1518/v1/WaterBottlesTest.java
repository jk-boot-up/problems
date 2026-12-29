package com.jk.explore.problems.leetcode.p1518.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WaterBottlesTest {

    private final WaterBottles solution = new WaterBottles();

    @Test
    void examples() {
        assertEquals(13, solution.numWaterBottles(9, 3));
        assertEquals(19, solution.numWaterBottles(15, 4));
        assertEquals(1, solution.numWaterBottles(1, 2));
        assertEquals(3, solution.numWaterBottles(2, 2));
    }
}
