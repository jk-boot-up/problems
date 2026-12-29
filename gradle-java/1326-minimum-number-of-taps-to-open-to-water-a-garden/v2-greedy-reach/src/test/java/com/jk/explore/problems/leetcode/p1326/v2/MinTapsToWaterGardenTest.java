package com.jk.explore.problems.leetcode.p1326.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinTapsToWaterGardenTest {

    private final MinTapsToWaterGarden solution = new MinTapsToWaterGarden();

    @Test
    void examples() {
        assertEquals(1, solution.minTaps(5, new int[]{3, 4, 1, 1, 0, 0}));
        assertEquals(-1, solution.minTaps(3, new int[]{0, 0, 0, 0}));
        assertEquals(3, solution.minTaps(7, new int[]{1, 2, 1, 0, 2, 1, 0, 1}));
        assertEquals(2, solution.minTaps(8, new int[]{4, 0, 0, 0, 0, 0, 0, 0, 4}));
    }
}
