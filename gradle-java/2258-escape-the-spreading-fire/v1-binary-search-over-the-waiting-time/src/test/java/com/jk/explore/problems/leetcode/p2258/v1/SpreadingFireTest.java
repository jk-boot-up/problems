package com.jk.explore.problems.leetcode.p2258.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpreadingFireTest {

    private final SpreadingFire solution = new SpreadingFire();

    @Test
    void examples() {
        assertEquals(3, solution.maximumMinutes(new int[][]{{0, 2, 0, 0, 0, 0, 0}, {0, 0, 0, 2, 2, 1, 0}, {0, 2, 0, 0, 1, 2, 0}, {0, 0, 2, 2, 2, 0, 2}, {0, 0, 0, 0, 0, 0, 0}}));
        assertEquals(-1, solution.maximumMinutes(new int[][]{{0, 0, 0, 0}, {0, 1, 2, 0}, {0, 2, 0, 0}}));
        assertEquals(1000000000, solution.maximumMinutes(new int[][]{{0, 0, 0}, {2, 2, 0}, {1, 2, 0}}));
    }
}
