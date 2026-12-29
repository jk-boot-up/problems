package com.jk.explore.problems.leetcode.p2101.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DetonateBombsTest {

    private final DetonateBombs solution = new DetonateBombs();

    @Test
    void examples() {
        assertEquals(2, solution.maximumDetonation(new int[][]{{2, 1, 3}, {6, 1, 4}}));
        assertEquals(1, solution.maximumDetonation(new int[][]{{1, 1, 5}, {10, 10, 5}}));
        assertEquals(5, solution.maximumDetonation(new int[][]{{1, 2, 3}, {2, 3, 1}, {3, 4, 2}, {4, 5, 3}, {5, 6, 4}}));
        assertEquals(1, solution.maximumDetonation(new int[][]{{1, 1, 100000}, {100000, 100000, 1}}));
    }
}
