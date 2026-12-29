package com.jk.explore.problems.leetcode.p1465.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestCakePieceTest {

    private final LargestCakePiece solution = new LargestCakePiece();

    @Test
    void examples() {
        assertEquals(4, solution.maxArea(5, 4, new int[]{1, 2, 4}, new int[]{1, 3}));
        assertEquals(6, solution.maxArea(5, 4, new int[]{3, 1}, new int[]{1}));
        assertEquals(9, solution.maxArea(5, 4, new int[]{3}, new int[]{3}));
        assertEquals(81, solution.maxArea(1000000000, 1000000000, new int[]{2}, new int[]{2}));
    }
}
