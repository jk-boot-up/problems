package com.jk.explore.problems.leetcode.p0886.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PossibleBipartitionTest {

    private final PossibleBipartition solution = new PossibleBipartition();

    @Test
    void examples() {
        assertTrue(solution.possibleBipartition(4, new int[][]{{1, 2}, {1, 3}, {2, 4}}));
        assertFalse(solution.possibleBipartition(3, new int[][]{{1, 2}, {1, 3}, {2, 3}}));
        assertFalse(solution.possibleBipartition(5, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 5}, {1, 5}}));
        assertTrue(solution.possibleBipartition(1, new int[][]{}));
        assertTrue(solution.possibleBipartition(6, new int[][]{{1, 2}, {3, 4}, {5, 6}, {1, 4}, {3, 6}}));
    }
}
