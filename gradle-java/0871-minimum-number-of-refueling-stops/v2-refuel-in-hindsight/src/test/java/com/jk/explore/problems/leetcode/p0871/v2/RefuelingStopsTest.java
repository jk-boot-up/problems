package com.jk.explore.problems.leetcode.p0871.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RefuelingStopsTest {

    private final RefuelingStops solution = new RefuelingStops();

    @Test
    void examples() {
        assertEquals(0, solution.minRefuelStops(1, 1, new int[][]{}));
        assertEquals(-1, solution.minRefuelStops(100, 1, new int[][]{{10, 100}}));
        assertEquals(2, solution.minRefuelStops(100, 10, new int[][]{{10, 60}, {20, 30}, {30, 30}, {60, 40}}));
        assertEquals(-1, solution.minRefuelStops(1000, 83, new int[][]{{25, 27}, {36, 187}, {140, 186}, {378, 6}, {492, 202}, {517, 89}, {579, 234}, {673, 86}, {808, 53}, {954, 49}}));
    }
}
