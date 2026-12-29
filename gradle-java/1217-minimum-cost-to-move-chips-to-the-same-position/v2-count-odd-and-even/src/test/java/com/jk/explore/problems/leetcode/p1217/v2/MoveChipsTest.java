package com.jk.explore.problems.leetcode.p1217.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MoveChipsTest {

    private final MoveChips solution = new MoveChips();

    @Test
    void examples() {
        assertEquals(1, solution.minCostToMoveChips(new int[]{1, 2, 3}));
        assertEquals(2, solution.minCostToMoveChips(new int[]{2, 2, 2, 3, 3}));
        assertEquals(1, solution.minCostToMoveChips(new int[]{1, 1000000000}));
        assertEquals(0, solution.minCostToMoveChips(new int[]{4, 8}));
    }
}
