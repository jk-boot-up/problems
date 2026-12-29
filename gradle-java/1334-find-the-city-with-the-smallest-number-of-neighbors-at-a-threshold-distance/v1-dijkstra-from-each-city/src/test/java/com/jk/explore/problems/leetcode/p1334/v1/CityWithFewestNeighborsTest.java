package com.jk.explore.problems.leetcode.p1334.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CityWithFewestNeighborsTest {

    private final CityWithFewestNeighbors solution = new CityWithFewestNeighbors();

    @Test
    void examples() {
        assertEquals(3, solution.findTheCity(4, new int[][]{{0, 1, 3}, {1, 2, 1}, {1, 3, 4}, {2, 3, 1}}, 4));
        assertEquals(0, solution.findTheCity(5, new int[][]{{0, 1, 2}, {0, 4, 8}, {1, 2, 3}, {1, 4, 2}, {2, 3, 1}, {3, 4, 1}}, 2));
        assertEquals(2, solution.findTheCity(3, new int[][]{{0, 1, 1}}, 5));
    }
}
