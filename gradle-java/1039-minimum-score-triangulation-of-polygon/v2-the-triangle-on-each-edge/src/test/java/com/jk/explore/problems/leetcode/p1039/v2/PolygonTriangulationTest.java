package com.jk.explore.problems.leetcode.p1039.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PolygonTriangulationTest {

    private final PolygonTriangulation solution = new PolygonTriangulation();

    @Test
    void examples() {
        assertEquals(6, solution.minScoreTriangulation(new int[]{1, 2, 3}));
        assertEquals(144, solution.minScoreTriangulation(new int[]{3, 7, 4, 5}));
        assertEquals(13, solution.minScoreTriangulation(new int[]{1, 3, 1, 4, 1, 5}));
    }
}
