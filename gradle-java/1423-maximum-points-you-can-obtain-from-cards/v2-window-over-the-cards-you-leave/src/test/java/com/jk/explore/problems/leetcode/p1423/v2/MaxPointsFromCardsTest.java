package com.jk.explore.problems.leetcode.p1423.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxPointsFromCardsTest {

    private final MaxPointsFromCards solution = new MaxPointsFromCards();

    @Test
    void examples() {
        assertEquals(12, solution.maxScore(new int[]{1, 2, 3, 4, 5, 6, 1}, 3));
        assertEquals(4, solution.maxScore(new int[]{2, 2, 2}, 2));
        assertEquals(55, solution.maxScore(new int[]{9, 7, 7, 9, 7, 7, 9}, 7));
        assertEquals(202, solution.maxScore(new int[]{1, 79, 80, 1, 1, 1, 200, 1}, 3));
    }
}
