package com.jk.explore.problems.leetcode.p2366.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumReplacementsTest {

    private final MinimumReplacements solution = new MinimumReplacements();

    @Test
    void examples() {
        assertEquals(2L, solution.minimumReplacement(new int[]{3, 9, 3}));
        assertEquals(0L, solution.minimumReplacement(new int[]{1, 2, 3, 4, 5}));
        assertEquals(6L, solution.minimumReplacement(new int[]{12, 9, 7, 6, 17, 19, 21}));
        assertEquals(99999L, solution.minimumReplacement(new int[]{100000, 1}));
    }
}
