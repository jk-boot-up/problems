package com.jk.explore.problems.leetcode.p0174.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DungeonGameTest {

    private final DungeonGame solution = new DungeonGame();

    @Test
    void examples() {
        assertEquals(7, solution.calculateMinimumHP(new int[][]{{-2, -3, 3}, {-5, -10, 1}, {10, 30, -5}}));
        assertEquals(1, solution.calculateMinimumHP(new int[][]{{0}}));
        assertEquals(1, solution.calculateMinimumHP(new int[][]{{100}}));
        assertEquals(4, solution.calculateMinimumHP(new int[][]{{-1, -2}}));
    }
}
