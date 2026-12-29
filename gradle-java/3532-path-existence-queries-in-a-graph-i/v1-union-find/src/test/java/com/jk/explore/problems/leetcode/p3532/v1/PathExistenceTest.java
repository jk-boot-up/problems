package com.jk.explore.problems.leetcode.p3532.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PathExistenceTest {

    private final PathExistence solution = new PathExistence();

    @Test
    void examples() {
        assertArrayEquals(new boolean[]{true, false}, solution.pathExistenceQueries(2, new int[]{1, 3}, 1, new int[][]{{0, 0}, {0, 1}}));
        assertArrayEquals(new boolean[]{false, false, true, true}, solution.pathExistenceQueries(4, new int[]{2, 5, 6, 8}, 2, new int[][]{{0, 1}, {0, 2}, {1, 3}, {2, 3}}));
        assertArrayEquals(new boolean[]{true}, solution.pathExistenceQueries(3, new int[]{4, 4, 4}, 0, new int[][]{{2, 0}}));
    }
}
