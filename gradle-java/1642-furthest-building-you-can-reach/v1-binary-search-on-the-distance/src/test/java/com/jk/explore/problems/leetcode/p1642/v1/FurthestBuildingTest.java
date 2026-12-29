package com.jk.explore.problems.leetcode.p1642.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FurthestBuildingTest {

    private final FurthestBuilding solution = new FurthestBuilding();

    @Test
    void examples() {
        assertEquals(4, solution.furthestBuilding(new int[]{4, 2, 7, 6, 9, 14, 12}, 5, 1));
        assertEquals(7, solution.furthestBuilding(new int[]{4, 12, 2, 7, 3, 18, 20, 3, 19}, 10, 2));
        assertEquals(3, solution.furthestBuilding(new int[]{14, 3, 19, 3}, 17, 0));
        assertEquals(0, solution.furthestBuilding(new int[]{5}, 0, 0));
    }
}
