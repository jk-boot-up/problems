package com.jk.explore.problems.leetcode.p2078.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FurthestHousesTest {

    private final FurthestHouses solution = new FurthestHouses();

    @Test
    void examples() {
        assertEquals(3, solution.maxDistance(new int[]{1, 1, 1, 6, 1, 1, 1}));
        assertEquals(4, solution.maxDistance(new int[]{1, 8, 3, 8, 3}));
        assertEquals(1, solution.maxDistance(new int[]{0, 1}));
        assertEquals(4, solution.maxDistance(new int[]{2, 3, 2, 2, 5, 2}));
    }
}
