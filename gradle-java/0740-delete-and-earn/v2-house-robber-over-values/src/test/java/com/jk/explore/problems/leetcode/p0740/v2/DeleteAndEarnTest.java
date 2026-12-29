package com.jk.explore.problems.leetcode.p0740.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DeleteAndEarnTest {

    private final DeleteAndEarn solution = new DeleteAndEarn();

    @Test
    void examples() {
        assertEquals(6, solution.deleteAndEarn(new int[]{3, 4, 2}));
        assertEquals(9, solution.deleteAndEarn(new int[]{2, 2, 3, 3, 3, 4}));
        assertEquals(18, solution.deleteAndEarn(new int[]{1, 1, 1, 2, 4, 5, 5, 5, 6}));
        assertEquals(1, solution.deleteAndEarn(new int[]{1}));
    }
}
