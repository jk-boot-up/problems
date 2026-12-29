package com.jk.explore.problems.leetcode.p1840.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumBuildingHeightTest {

    private final MaximumBuildingHeight solution = new MaximumBuildingHeight();

    @Test
    void examples() {
        assertEquals(2, solution.maxBuilding(5, new int[][]{{2, 1}, {4, 1}}));
        assertEquals(5, solution.maxBuilding(6, new int[][]{}));
        assertEquals(5, solution.maxBuilding(10, new int[][]{{5, 3}, {2, 5}, {7, 4}, {10, 3}}));
        assertEquals(999999999, solution.maxBuilding(1000000000, new int[][]{}));
    }
}
