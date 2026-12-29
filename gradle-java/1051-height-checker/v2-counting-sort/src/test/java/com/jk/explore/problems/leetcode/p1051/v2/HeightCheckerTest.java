package com.jk.explore.problems.leetcode.p1051.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HeightCheckerTest {

    private final HeightChecker solution = new HeightChecker();

    @Test
    void examples() {
        assertEquals(3, solution.heightChecker(new int[]{1, 1, 4, 2, 1, 3}));
        assertEquals(5, solution.heightChecker(new int[]{5, 1, 2, 3, 4}));
        assertEquals(0, solution.heightChecker(new int[]{1, 2, 3, 4, 5}));
    }
}
