package com.jk.explore.problems.leetcode.p2257.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountUnguardedTest {

    private final CountUnguarded solution = new CountUnguarded();

    @Test
    void examples() {
        assertEquals(7, solution.countUnguarded(4, 6, new int[][]{{0, 0}, {1, 1}, {2, 3}}, new int[][]{{0, 1}, {2, 2}, {1, 4}}));
        assertEquals(4, solution.countUnguarded(3, 3, new int[][]{{1, 1}}, new int[][]{{0, 1}, {1, 0}, {2, 1}, {1, 2}}));
        assertEquals(0, solution.countUnguarded(1, 3, new int[][]{{0, 1}}, new int[][]{}));
    }
}
